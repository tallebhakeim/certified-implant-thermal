"""Axisymmetric magneto-quasi-static eddy currents driven by coaxial circular coils.

Azimuthal vector potential A = A_phi(r, z), meridian plane, 2 pi factor dropped:

    int (1/mu0) (grad A . grad v + A v / r^2) r dA + j omega int sigma A v r dA = sum_c N_c I_c r_c v(r_c, z_c)

A = 0 on the axis and on the outer air boundary (R_air >> coil size).  The induced field is
purely azimuthal, E = -j omega A, and is everywhere tangent to the (rotationally symmetric)
tissue interfaces, so no interface charge builds up and no scalar potential is needed: the
formulation is exact within the quasi-static regime (13.56 MHz, free-space wavelength 22 m).
Coils are filaments placed on mesh nodes.

Validation helpers: the closed-form vector potential of a filamentary loop and the Maxwell
mutual inductance of two coaxial loops (complete elliptic integrals).
"""
from __future__ import annotations

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.special import ellipk, ellipe

from .pennes_axi_cert import QBARY, QW

MU0 = 4e-7 * np.pi


def loop_A(a, z0, r, z, I=1.0):
    """A_phi of a filamentary loop of radius a at height z0 carrying current I (closed form)."""
    r = np.asarray(r, float); dz = np.asarray(z, float) - z0
    m = 4 * a * r / ((a + r) ** 2 + dz ** 2)
    k = np.sqrt(m)
    with np.errstate(divide="ignore", invalid="ignore"):
        A = MU0 * I / (np.pi * k) * np.sqrt(a / r) * ((1 - m / 2) * ellipk(m) - ellipe(m))
    return np.where(r > 0, A, 0.0)


def mutual_coaxial(a1, a2, d):
    """Maxwell mutual inductance (H) of two coaxial single-turn loops at axial distance d."""
    m = 4 * a1 * a2 / ((a1 + a2) ** 2 + d ** 2)
    k = np.sqrt(m)
    return MU0 * np.sqrt(a1 * a2) * ((2 / k - k) * ellipk(m) - 2 / k * ellipe(m))


def self_loop(a, wire_r, N=1):
    """Low-frequency self inductance of an N-turn circular loop (thin wire)."""
    return MU0 * N ** 2 * a * (np.log(8 * a / wire_r) - 2.0)


class AxiEddy:
    def __init__(self, pts, tris, sigma, omega, outer_R=None, axis_tol=1e-12):
        self.pts = np.asarray(pts, float); self.tris = np.asarray(tris, int)
        P = self.pts[self.tris]
        self.area = 0.5 * np.abs((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1])
                                 - (P[:, 2, 0] - P[:, 0, 0]) * (P[:, 1, 1] - P[:, 0, 1]))
        self.P = P; self.np_ = len(self.pts); nt = len(self.tris)
        rq = np.einsum("qi,ti->tq", QBARY, P[:, :, 0])
        x, y = P[:, :, 0], P[:, :, 1]
        sa = 2 * 0.5 * ((P[:, 1, 0] - P[:, 0, 0]) * (P[:, 2, 1] - P[:, 0, 1]) - (P[:, 2, 0] - P[:, 0, 0]) * (P[:, 1, 1] - P[:, 0, 1]))
        b = np.stack([y[:, 1] - y[:, 2], y[:, 2] - y[:, 0], y[:, 0] - y[:, 1]], 1) / sa[:, None]
        c = np.stack([x[:, 2] - x[:, 1], x[:, 0] - x[:, 2], x[:, 1] - x[:, 0]], 1) / sa[:, None]
        G = np.stack([b, c], 2)
        wq = QW[None, :] * self.area[:, None]                          # (nt,Q)
        lam = QBARY                                                    # (Q,3)
        Ir = (wq * rq).sum(1)                                          # int r dA
        Kg = np.einsum("tid,tjd->tij", G, G) * Ir[:, None, None]
        Kr = np.einsum("tq,qi,qj->tij", wq / rq, lam, lam)             # int phi phi / r
        Mr = np.einsum("tq,qi,qj->tij", wq * rq, lam, lam)             # int phi phi r
        self.Mr = Mr; self.rq = rq; self.wq = wq
        sig = np.broadcast_to(np.asarray(sigma, float), (nt,))
        Kloc = (Kg + Kr) / MU0 + 1j * omega * sig[:, None, None] * Mr
        I = np.repeat(self.tris, 3, axis=1).ravel(); J = np.tile(self.tris, (1, 3)).ravel()
        A = sp.csr_matrix((Kloc.ravel(), (I, J)), shape=(self.np_, self.np_))
        r = self.pts[:, 0]; rho = np.hypot(*self.pts.T)
        R = outer_R if outer_R is not None else rho.max()
        fixed = (r <= axis_tol) | (rho >= R * (1 - 1e-6))
        self.free = np.where(~fixed)[0]
        self.Af = A[self.free][:, self.free].tocsc()
        self.lu = spla.splu(self.Af)
        self.omega = omega; self.sigma = sig

    def solve(self, sources):
        """sources: list of (node, N*I complex).  Returns nodal A_phi (complex)."""
        rhs = np.zeros(self.np_, complex)
        for node, NI in sources:
            rhs[node] += NI * self.pts[node, 0]
        A = np.zeros(self.np_, complex)
        A[self.free] = self.lu.solve(rhs[self.free])
        return A

    def joule_density(self, A):
        """Element-average time-averaged Joule density sigma |E|^2 / 2 (W/m^3), r-weighted."""
        Aq = np.einsum("qi,ti->tq", QBARY, A[self.tris])
        p = 0.5 * self.sigma[:, None] * self.omega ** 2 * np.abs(Aq) ** 2
        return (p * self.wq * self.rq).sum(1) / (self.wq * self.rq).sum(1)

    def E_peak_elem(self, A):
        """Max |E| (peak phasor amplitude, V/m) over the quadrature points of each element."""
        Aq = np.einsum("qi,ti->tq", QBARY, A[self.tris])
        return self.omega * np.abs(Aq).max(1)

    def power(self, A, mask=None):
        p = self.joule_density(A)
        vol = 2 * np.pi * (self.wq * self.rq).sum(1)
        if mask is not None:
            p = p[mask]; vol = vol[mask]
        return float((p * vol).sum())
