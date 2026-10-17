"""Certified goal-oriented bounds for the axisymmetric Pennes bioheat equation.

Steady temperature RISE theta (K) above the unperturbed baseline, in the meridian plane (r, z):

    -div(k grad theta) + W theta = q        in Omega   (2 pi r weighted measure)
    -k d theta/dn = h theta                 on the outer skin (Robin, h >= 0)
    d theta/dn = 0                          on the symmetry axis r = 0

k: conductivity (W/m/K), W = rho_b c_b omega_b rho_t: perfusion coefficient (W/m^3/K),
q: volumetric heat source (W/m^3).  The 2 pi factor is dropped everywhere (it cancels in every
average and in the error identity), so all integrals below are over the meridian plane with
the weight r.

Quantity of interest: the mean rise over a cell c, Q_c(theta) = int_c theta r dA / int_c r dA.
Two-sided bound (adjoint z_c solves the same operator with source 1_c / V_c):

    Q_c(theta) = Q_c(theta_h) + R(theta_h; z_h) + B(e, eps),   |B(e, eps)| <= eta_theta * eta_z

where e and eps are the primal and adjoint errors and eta is a GUARANTEED energy-norm error
bound obtained from an equilibrated flux (Prager-Synge type):

    |||e|||^2 <= sum_K ( ||k^-1/2 (sigma + k grad theta_h)||_K + h_K/pi k_K^-1/2 ||rho||_K )^2
                 + ||h^-1/2 (sigma.n - h theta_h)||^2_Robin,
    rho = q - W theta_h - div_r sigma,   int_K rho r dA = 0  (weighted mean zero per element).

The element term uses the weighted Poincare inequality with constant diam(K)/pi, valid for a
log-concave weight on a convex set (Ferone, Nitsch and Trombetti 2012); r is log-concave.
sigma is a lowest-order Raviart-Thomas field (one flux per edge) minimising the flux and Robin
terms under the per-element weighted equilibrium constraint.  The constraint matrix does not
depend on the data, so ONE factorisation serves the primal problem and every adjoint.

Every integral is evaluated exactly: polynomial integrands with a degree-4 rule, the 1/r term
of div_r sigma in closed form.  The bound therefore holds for the meshed (polygonal) geometry
and the stated coefficients, up to floating-point round-off (reported).
"""
from __future__ import annotations

import math
import time
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

# degree-4 Dunavant rule (6 points), barycentric coordinates and weights (sum 1)
_A, _B = 0.445948490915965, 0.108103018168070
_C, _D = 0.091576213509771, 0.816847572980459
QBARY = np.array([[_A, _A, _B], [_A, _B, _A], [_B, _A, _A],
                  [_C, _C, _D], [_C, _D, _C], [_D, _C, _C]])
QW = np.array([0.223381589678011] * 3 + [0.109951743655322] * 3)


def _inv_r_integral(P):
    """Exact int_K dA / r for triangles P (Nt,3,2), r = P[...,0] >= 0.
    Returns inf for triangles with an edge on the axis (handled by the caller)."""
    r = P[:, :, 0]; z = P[:, :, 1]
    o = np.argsort(r, axis=1)
    rs = np.take_along_axis(r, o, 1); zs = np.take_along_axis(z, o, 1)
    r0, r1, r2 = rs.T; z0, z1, z2 = zs.T
    den = np.where(r2 - r0 > 0, r2 - r0, 1.0)
    zl = z0 + (z2 - z0) * (r1 - r0) / den
    L1 = np.abs(z1 - zl)
    out = np.zeros(len(P))

    def piece(ra, rb, La, Lb):
        w = rb - ra
        ok = w > 1e-15 * np.maximum(rb, 1e-30)
        c1 = np.where(ok, (Lb - La) / np.where(ok, w, 1.0), 0.0)
        c0 = La - c1 * ra
        with np.errstate(divide="ignore", invalid="ignore"):
            lg = np.where(ra > 0, np.log(np.where(ra > 0, rb / np.where(ra > 0, ra, 1.0), 1.0)), np.inf)
            t0 = np.where(np.abs(c0) <= 1e-14 * (np.abs(La) + np.abs(Lb) + 1e-300), 0.0, c0 * lg)
        return np.where(ok, t0 + c1 * w, 0.0)

    out += piece(r0, r1, np.zeros_like(L1), L1)
    out += piece(r1, r2, L1, np.zeros_like(L1))
    return out


class AxiPennes:
    """P1 primal + RT0 equilibrated flux on a triangulation of the meridian half-plane r >= 0.

    pts (Np,2) = (r, z); tris (Nt,3); k, W per triangle; robin: dict edge(tuple sorted) -> h
    for every outer-boundary edge (h = 0 means adiabatic).  Edges on r = 0 are the axis.
    Boundary edges that are neither axis nor listed in `robin` are treated as adiabatic.
    """

    def __init__(self, pts, tris, k, W, robin_h_fn, axis_tol=1e-12, verbose=True, split_fn=None, kz=None):
        t0 = time.time()
        self.pts = np.asarray(pts, float); self.tris = np.asarray(tris, int).copy()
        P = self.pts[self.tris]
        ar = 0.5 * ((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1])
                    - (P[:, 2, 0] - P[:, 0, 0]) * (P[:, 1, 1] - P[:, 0, 1]))
        flip = ar < 0
        self.tris[flip] = self.tris[flip][:, [0, 2, 1]]
        self.P = P = self.pts[self.tris]
        self.area = np.abs(ar)
        self.nt, self.np_ = len(self.tris), len(self.pts)
        self.k = np.broadcast_to(np.asarray(k, float), (self.nt,)).copy()
        # optional orthotropic conductivity: k = k_r (radial), kz = k_z (axial); isotropic if kz is None
        self.kz = self.k.copy() if kz is None else np.broadcast_to(np.asarray(kz, float), (self.nt,)).copy()
        self.Kd = np.stack([self.k, self.kz], 1)                         # (Nt,2) diagonal tensor
        self.kmin = np.minimum(self.k, self.kz)
        self.W = np.broadcast_to(np.asarray(W, float), (self.nt,)).copy()
        self.rq = np.einsum("qi,ti->tq", QBARY, P[:, :, 0])
        self.zq = np.einsum("qi,ti->tq", QBARY, P[:, :, 1])
        self.rbar = P[:, :, 0].mean(1)
        self.vol = self.area * self.rbar                              # int_K r dA
        # P1 gradients
        x, y = P[:, :, 0], P[:, :, 1]
        b = np.stack([y[:, 1] - y[:, 2], y[:, 2] - y[:, 0], y[:, 0] - y[:, 1]], 1) / (2 * self.area[:, None])
        c = np.stack([x[:, 2] - x[:, 1], x[:, 0] - x[:, 2], x[:, 1] - x[:, 0]], 1) / (2 * self.area[:, None])
        self.grad = np.stack([b, c], 2)                                # (Nt,3,2) grad lambda_i
        # edges: local edge i is opposite vertex i
        loc = np.array([[1, 2], [2, 0], [0, 1]])
        en = self.tris[:, loc]                                         # (Nt,3,2)
        key = np.sort(en, 2).reshape(-1, 2)
        uniq, inv = np.unique(key, axis=0, return_inverse=True)
        self.edges = uniq; self.ne = len(uniq)
        self.t2e = inv.reshape(self.nt, 3)
        cnt = np.bincount(inv, minlength=self.ne)
        # orientation: + for the first triangle that owns the edge
        first = np.full(self.ne, -1)
        order = np.arange(self.nt * 3)
        first[inv[::-1]] = order[::-1]
        self.sgn = np.where(first[self.t2e] == np.arange(self.nt * 3).reshape(self.nt, 3), 1.0, -1.0)
        E = self.pts[self.edges]
        self.elen = np.hypot(*(E[:, 1] - E[:, 0]).T)
        self.ermid = E[:, :, 0].mean(1)
        bnd = cnt == 1
        on_axis = bnd & (np.abs(E[:, 0, 0]) <= axis_tol) & (np.abs(E[:, 1, 0]) <= axis_tol)
        self.h_edge = np.zeros(self.ne)
        other = bnd & ~on_axis
        mids = E.mean(1)
        self.h_edge[other] = robin_h_fn(mids[other])
        self.robin = other & (self.h_edge > 0)
        self.fixed = on_axis | (other & (self.h_edge <= 0))            # zero normal flux
        self.free = ~self.fixed
        self.bnd, self.axis = bnd, on_axis
        self.diam = np.max(np.stack([self.elen[self.t2e[:, i]] for i in range(3)], 1), 1)
        # flux DOFs: one per edge, two (one per side) on 'split' interior edges, which carry
        # line (interface) sources of adjoint problems for interface-mean quantities of interest
        self.split = np.zeros(self.ne, bool)
        if split_fn is not None:
            self.split[~bnd] = split_fn(mids[~bnd])
        self.split_edges = np.where(self.split)[0]
        extra = -np.ones(self.ne, int); extra[self.split_edges] = self.ne + np.arange(len(self.split_edges))
        second = (self.sgn < 0) & self.split[self.t2e]
        self.t2d = np.where(second, extra[self.t2e], self.t2e)
        self.dsgn = np.where(second, 1.0, self.sgn)
        self.ndof = self.ne + len(self.split_edges)
        self.dof_edge = np.r_[np.arange(self.ne), self.split_edges]
        self.inv_r = _inv_r_integral(P)
        self._assemble_primal()
        self._assemble_equilibration()
        if verbose:
            print(f"  AxiPennes: {self.np_} nodes, {self.nt} triangles, {self.ne} edges "
                  f"({self.robin.sum()} Robin, {self.axis.sum()} axis), setup {time.time()-t0:.1f}s", flush=True)

    # ------------------------------------------------------------------ primal P1
    def _assemble_primal(self):
        nt = self.nt
        G = self.grad
        Kloc = np.einsum("td,tid,tjd->tij", self.Kd, G, G) * self.vol[:, None, None]
        # mass int lambda_i lambda_j r dA, r = sum r_l lambda_l: exact
        r = self.P[:, :, 0]
        M = np.zeros((nt, 3, 3))
        for i in range(3):
            for j in range(3):
                for l in range(3):
                    a = np.zeros(3, int); a[i] += 1; a[j] += 1; a[l] += 1
                    fac = np.prod([math.factorial(v) for v in a]) / math.factorial(5) * 2
                    M[:, i, j] += fac * r[:, l]
        M *= self.area[:, None, None]
        Mloc = self.W[:, None, None] * M
        self.Mr = M                                                   # unweighted (by W) r-mass
        I = np.repeat(self.tris, 3, axis=1).ravel(); J = np.tile(self.tris, (1, 3)).ravel()
        A = sp.csr_matrix(((Kloc + Mloc).ravel(), (I, J)), shape=(self.np_, self.np_))
        # Robin int h phi_i phi_j r ds on each Robin edge (exact)
        e = np.where(self.robin)[0]
        if len(e):
            n0, n1 = self.edges[e, 0], self.edges[e, 1]
            r0, r1 = self.pts[n0, 0], self.pts[n1, 0]
            L, h = self.elen[e], self.h_edge[e]
            m00 = h * L * (3 * r0 + r1) / 12; m11 = h * L * (r0 + 3 * r1) / 12; m01 = h * L * (r0 + r1) / 12
            R = sp.csr_matrix((np.r_[m00, m11, m01, m01], (np.r_[n0, n1, n0, n1], np.r_[n0, n1, n1, n0])),
                              shape=(self.np_, self.np_))
            A = A + R
        self.A = A.tocsc()
        self.lu = spla.splu(self.A)

    def load(self, q):
        """Load vector for a piecewise-constant source q (per triangle), exact."""
        r = self.P[:, :, 0]
        # int lambda_i r dA = area (r_sum + r_i)/12
        loc = q[:, None] * self.area[:, None] * (r.sum(1)[:, None] + r) / 12
        f = np.zeros(self.np_); np.add.at(f, self.tris, loc)
        return f

    def solve(self, q):
        return self.lu.solve(self.load(q))

    def bilinear(self, u, v):
        return float(u @ (self.A @ v))

    # ------------------------------------------------------------------ RT0 equilibration
    def _rt0_at_quad(self):
        """phi_i at the quadrature points: (Nt,Q,3,2), phi_i = (x - p_i)/(2|K|)."""
        X = np.stack([self.rq, self.zq], 2)                            # (Nt,Q,2)
        return (X[:, :, None, :] - self.P[:, None, :, :]) / (2 * self.area[:, None, None, None])

    def _assemble_equilibration(self):
        nt = self.nt
        phi = self._rt0_at_quad()                                      # (Nt,Q,3,2)
        wq = QW[None, :] * self.area[:, None] * self.rq                # weights * r
        Mloc = np.einsum("tq,td,tqid,tqjd->tij", wq, 1.0 / self.Kd, phi, phi)
        Mloc *= self.dsgn[:, :, None] * self.dsgn[:, None, :]
        nd = self.ndof
        I = np.repeat(self.t2d, 3, axis=1).ravel(); J = np.tile(self.t2d, (1, 3)).ravel()
        M = sp.csr_matrix((Mloc.ravel(), (I, J)), shape=(nd, nd))
        # Robin boundary term int (1/h)(F/|e|)^2 r ds = F^2 rmid / (h |e|)
        e = np.where(self.robin)[0]
        M = M + sp.csr_matrix((self.ermid[e] / (self.h_edge[e] * self.elen[e]), (e, e)),
                              shape=(nd, nd))
        # constraints: sum_i s_i F_i rmid_i = int_K (q - W theta_h) r dA
        Bc = sp.csr_matrix(((self.dsgn * self.ermid[self.t2e]).ravel(),
                            (np.repeat(np.arange(nt), 3), self.t2d.ravel())), shape=(nt, nd))
        ns = len(self.split_edges)
        if ns:                                                         # F_a + F_b = -g |e| on split edges
            Bj = sp.csr_matrix((np.ones(2 * ns), (np.r_[np.arange(ns), np.arange(ns)],
                                np.r_[self.split_edges, self.ne + np.arange(ns)])), shape=(ns, nd))
            Bc = sp.vstack([Bc, Bj]).tocsr()
        freed = np.r_[self.free, np.ones(ns, bool)]
        fr = np.where(freed)[0]
        self.free_idx = fr
        Mf = M[fr][:, fr]; Bf = Bc[:, fr]
        KKT = sp.bmat([[2 * Mf, Bf.T], [Bf, None]], format="csc")
        t0 = time.time()
        self.kkt_lu = spla.splu(KKT)
        self.kkt_time = time.time() - t0
        self.phi_q = phi; self.wq = wq; self.Bc = Bc

    def equilibrate(self, theta, q, g_line=None, g_bnd=None):
        """Return (eta, details) for the P1 field theta with source q (per triangle) and an optional
        line source g_line (W/m^2 in the meridian sense, constant per split edge)."""
        nt = self.nt
        th_q = np.einsum("qi,ti->tq", QBARY, theta[self.tris])          # theta_h at quad points
        gth = np.einsum("ti,tid->td", theta[self.tris], self.grad)     # (Nt,2)
        # linear term: 2 F^T d,  d_i = s_i int phi_i . grad theta_h r dA
        dloc = np.einsum("tq,tqid,td->ti", self.wq, self.phi_q, gth) * self.dsgn
        d = np.zeros(self.ndof); np.add.at(d, self.t2d, dloc)
        # Robin linear term: -(2) F theta_h rmid... int (1/h)(F/|e| - h th)^2 r ds:
        #   cross term -2 int (F/|e|) th r ds = -2 F * (1/|e|) int th r ds
        e = np.where(self.robin)[0]
        n0, n1 = self.edges[e, 0], self.edges[e, 1]
        r0, r1 = self.pts[n0, 0], self.pts[n1, 0]
        t0_, t1_ = theta[n0], theta[n1]
        if g_bnd is not None:                                          # boundary source of an adjoint:
            gb = np.asarray(g_bnd, float)[e] / self.h_edge[e]           # k dz/dn + h z = g  <=>  shift z by g/h
            t0_, t1_ = t0_ - gb, t1_ - gb
        int_thr = self.elen[e] * (t0_ * (2 * r0 + r1) + t1_ * (r0 + 2 * r1)) / 6   # int th r ds
        d[e] -= int_thr / self.elen[e]
        # constraint rhs
        r = self.P[:, :, 0]
        bq = self.area * q * self.rbar                                 # int q r
        bW = self.W * np.einsum("tij,tj->ti", self.Mr, theta[self.tris]).sum(1)   # int W th r
        b = bq - bW
        ns = len(self.split_edges)
        if ns:
            gl = np.zeros(ns) if g_line is None else np.asarray(g_line, float)
            b = np.r_[b, -gl * self.elen[self.split_edges]]
        fr = self.free_idx
        rhs = np.r_[-2 * d[fr], b]
        sol = self.kkt_lu.solve(rhs)
        F = np.zeros(self.ndof); F[fr] = sol[:len(fr)]
        # ---- estimators
        Fl = F[self.t2d] * self.dsgn                                   # (Nt,3) local outward fluxes
        sig_q = np.einsum("ti,tqid->tqd", Fl, self.phi_q)              # sigma at quad pts
        diff = sig_q + (self.Kd * gth)[:, None, :]
        etaF2 = np.einsum("tq,td,tqd,tqd->t", self.wq, 1.0 / self.Kd, diff, diff)
        beta = Fl.sum(1) / (2 * self.area)
        alpha = -(Fl * r).sum(1) / (2 * self.area)
        p_q = q[:, None] - self.W[:, None] * th_q - 3 * beta[:, None]   # rho = p - alpha / r
        Ip2r = np.einsum("tq,tq->t", self.wq, p_q ** 2)
        Ip = np.einsum("tq,tq->t", QW[None, :] * self.area[:, None], p_q)
        with np.errstate(invalid="ignore"):
            Ia = np.where(alpha == 0.0, 0.0, alpha ** 2 * self.inv_r)
        rho2 = np.maximum(Ip2r - 2 * alpha * Ip + Ia, 0.0)
        etaR = self.diam / (np.pi * np.sqrt(self.kmin)) * np.sqrt(rho2)
        sn = F[e] / self.elen[e]
        # boundary term int (1/h)(sn - h th)^2 r ds, th linear on the edge: exact
        hh = self.h_edge[e]
        a0, a1 = sn - hh * t0_, sn - hh * t1_                          # residual at both ends
        etaG2 = (self.elen[e] / hh) * (a0 * a0 * (3 * r0 + r1) + 2 * a0 * a1 * (r0 + r1)
                                        + a1 * a1 * (r0 + 3 * r1)) / 12
        cres = self.Bc @ F - b
        eta2 = np.sum((np.sqrt(etaF2) + etaR) ** 2) + etaG2.sum()
        det = dict(etaF=np.sqrt(etaF2.sum()), etaR=np.sqrt((etaR ** 2).sum()), etaG=np.sqrt(etaG2.sum()),
                   eta_K=np.sqrt(etaF2) + etaR, constraint_res=float(np.abs(cres).max() / (np.abs(b).max() + 1e-300)),
                   F=F)
        return float(np.sqrt(eta2)), det

    # ------------------------------------------------------------------ goal-oriented bracket
    def cell_source(self, cell_mask):
        V = self.vol[cell_mask].sum()
        g = np.zeros(self.nt); g[cell_mask] = 1.0 / V
        return g

    def mean(self, theta, cell_mask):
        loc = np.einsum("tij,tj->ti", self.Mr, theta[self.tris])      # int lambda_i th r? (sum_i = int th r)
        return float(loc[cell_mask].sum() / self.vol[cell_mask].sum())

    def bracket(self, theta, q, cells, eta_theta=None, return_all=False):
        """Certified brackets [lo, up] of the cell means of the exact rise for each cell mask."""
        if eta_theta is None:
            eta_theta, _ = self.equilibrate(theta, q)
        fq = self.load(q)
        out = []
        for cm in cells:
            g = self.cell_source(cm)
            z = self.lu.solve(self.load(g))
            eta_z, _ = self.equilibrate(z, g)
            Qh = self.mean(theta, cm)
            Rz = float(fq @ z - theta @ (self.A @ z))                  # primal residual on z_h
            c = Qh + Rz; w = eta_theta * eta_z
            out.append((c - w, c + w, Qh, eta_z))
        return np.array(out), eta_theta

    # ------------------------------------------------------------------ interface (line) means
    def _line_parts(self, edge_idx):
        n0, n1 = self.edges[edge_idx, 0], self.edges[edge_idx, 1]
        r0, r1 = self.pts[n0, 0], self.pts[n1, 0]
        L = self.elen[edge_idx]
        return n0, n1, r0, r1, L

    def line_mean(self, theta, edge_idx):
        n0, n1, r0, r1, L = self._line_parts(edge_idx)
        num = (L * (theta[n0] * (2 * r0 + r1) + theta[n1] * (r0 + 2 * r1)) / 6).sum()
        return float(num / (L * (r0 + r1) / 2).sum())

    def bracket_line(self, theta, q, segments, eta_theta=None):
        """Certified brackets of the r-weighted mean of the exact rise over interface segments
        (lists of SPLIT edge indices), e.g. faces of the implant (ISO 14708-1 surface temperature)."""
        if eta_theta is None:
            eta_theta, _ = self.equilibrate(theta, q)
        fq = self.load(q)
        pos = -np.ones(self.ne, int); pos[self.split_edges] = np.arange(len(self.split_edges))
        out = []
        for seg in segments:
            seg = np.asarray(seg, int)
            assert (pos[seg] >= 0).all(), "segment edges must be split edges"
            n0, n1, r0, r1, L = self._line_parts(seg)
            g = 1.0 / (L * (r0 + r1) / 2).sum()
            f = np.zeros(self.np_)
            np.add.at(f, n0, g * L * (2 * r0 + r1) / 6); np.add.at(f, n1, g * L * (r0 + 2 * r1) / 6)
            z = self.lu.solve(f)
            gl = np.zeros(len(self.split_edges)); gl[pos[seg]] = g
            eta_z, _ = self.equilibrate(z, np.zeros(self.nt), g_line=gl)
            Qh = self.line_mean(theta, seg)
            Rz = float(fq @ z - theta @ (self.A @ z))
            c = Qh + Rz; w = eta_theta * eta_z
            out.append((c - w, c + w, Qh, eta_z))
        return np.array(out), eta_theta

    # ------------------------------------------------------------------ outer-surface (Robin) means
    def bracket_boundary(self, theta, q, segments, eta_theta=None):
        """Certified brackets of the r-weighted mean of the exact rise over segments of the cooled
        (Robin, h > 0) boundary, e.g. the surface seen by an infrared camera.  The adjoint carries the
        boundary source g = 1/|segment| through k dz/dn + h z = g."""
        if eta_theta is None:
            eta_theta, _ = self.equilibrate(theta, q)
        fq = self.load(q)
        out = []
        for seg in segments:
            seg = np.asarray(seg, int)
            assert self.robin[seg].all(), "segment edges must be Robin edges with h > 0"
            n0, n1, r0, r1, L = self._line_parts(seg)
            g = 1.0 / (L * (r0 + r1) / 2).sum()
            f = np.zeros(self.np_)
            np.add.at(f, n0, g * L * (2 * r0 + r1) / 6); np.add.at(f, n1, g * L * (r0 + 2 * r1) / 6)
            z = self.lu.solve(f)
            gb = np.zeros(self.ne); gb[seg] = g
            eta_z, _ = self.equilibrate(z, np.zeros(self.nt), g_bnd=gb)
            Qh = self.line_mean(theta, seg)
            Rz = float(fq @ z - theta @ (self.A @ z))
            c = Qh + Rz; w = eta_theta * eta_z
            out.append((c - w, c + w, Qh, eta_z))
        return np.array(out), eta_theta
