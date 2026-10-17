"""Article 9 (v2): certified thermal dosimetry of an inductively charged cortical implant.

One axisymmetric model carries all the physics on ONE conformal mesh:
  1. inductive link at 13.56 MHz (coaxial charger and receiver coils, eddy currents in tissue);
  2. power budget: received power -> stored + dissipated in the implant; tissue absorption;
  3. Pennes steady rise with certified two-sided bounds on the mean rise of every cortex cell
     and every implant-contact cell (goal-oriented, equilibrated RT0 flux).
Engine: CERTEX (certex.pennes_axi_cert, certex.eddy_axi, certex.implant_axi).
"""
import sys, time
from dataclasses import dataclass, field, asdict
import numpy as np
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.implant_axi import (HeadGeom, build_head_mesh, submesh, thermal_coeffs, scalp_robin,
                                SIGMA_13M56, THERMAL, AIR, SCALP, SKULL, CSF, BRAIN, IMPLANT, NAMES)
from certex.pennes_axi_cert import AxiPennes
from certex.eddy_axi import AxiEddy, mutual_coaxial, self_loop, MU0

F_HZ = 13.56e6


@dataclass
class Link:
    N1: int = 5; wire1: float = 0.5e-3; Q1: float = 100.0      # charger coil
    N2: int = 8; wire2: float = 0.1e-3; Q2: float = 30.0       # implant receiver coil
    P_load: float = 0.100                                     # power delivered to the rectifier (W)
    eta_conv: float = 0.55                                    # rectifier + charger + battery: stored / delivered


@dataclass
class Scenario:
    P_elec: float = 0.025          # electronics dissipation (W), always on
    charging: bool = False
    h_air: float = 10.0            # skin-to-air heat transfer (W/m2/K)
    h_charger: float = 0.0         # under the charger footprint while charging
    r_charger: float = 0.030       # charger footprint radius (m)
    thermal_over: dict = field(default_factory=dict)   # per-region overrides, e.g. {BRAIN: {"perf": 280}}
    source: str = "uniform"        # implant heat distribution: uniform | bottom (lower half only)
    scar: float = 0.0              # thickness (m) of a reduced-perfusion cortical layer under the implant
    scar_factor: float = 1.0       # perfusion multiplier in that layer


def link_design(g: HeadGeom, L: Link, M):
    w = 2 * np.pi * F_HZ
    L1 = self_loop(g.tx[0], L.wire1, L.N1); L2 = self_loop(g.rx_pos[0], L.wire2, L.N2)
    R1 = w * L1 / L.Q1; R2 = w * L2 / L.Q2
    kc = M / np.sqrt(L1 * L2)
    fom = kc ** 2 * L.Q1 * L.Q2
    RL = R2 * np.sqrt(1 + fom)                               # efficiency-optimal load
    eta_link = fom / (1 + np.sqrt(1 + fom)) ** 2
    I2 = np.sqrt(L.P_load / RL)                              # receiver current (peak? -> use rms below)
    # use RMS phasors throughout: P = I_rms^2 R
    I1 = I2 * (R2 + RL) / (w * M)
    return dict(w=w, L1=L1, L2=L2, R1=R1, R2=R2, k=kc, fom=fom, RL=RL, eta_link=eta_link,
                I1_rms=I1, I2_rms=I2, P_coil2=I2 ** 2 * R2, P_coil1=I1 ** 2 * R1,
                P_in=L.P_load / eta_link)


def build(g=HeadGeom(), hmin=0.3e-3, hmax=4e-3):
    hm = build_head_mesh(g, hmin=hmin, hmax=hmax, with_air=True)
    return hm


def eddy_fields(hm, L: Link):
    g = hm.geom
    sig = np.array([SIGMA_13M56[r] for r in hm.reg])
    w = 2 * np.pi * F_HZ
    E = AxiEddy(hm.pts, hm.tris, sig, w, outer_R=g.R_air)
    A1 = E.solve([(hm.tx_node, L.N1 * 1.0)])                 # 1 A rms in the charger coil
    A2 = E.solve([(hm.rx_node, L.N2 * 1.0)])                 # 1 A rms in the receiver coil
    M_turns = L.N2 * 2 * np.pi * hm.pts[hm.rx_node, 0] * A1[hm.rx_node].real
    M_exact = L.N1 * L.N2 * mutual_coaxial(g.tx[0], g.rx_pos[0], g.tx[1] - g.rx_pos[1])
    return E, A1, A2, M_turns, M_exact


def tissue_problem(hm, sc: Scenario):
    keep = hm.reg != AIR
    pts, tris, idx = submesh(hm, keep)
    reg = hm.reg[keep]
    over = {k: dict(v) for k, v in sc.thermal_over.items()}
    k, W, rc = thermal_coeffs(reg, over)
    if sc.scar > 0:
        cen = pts[tris].mean(1); rho = np.hypot(*cen.T)
        g = hm.geom
        under = (reg == BRAIN) & (rho > g.R_brain - sc.scar) & (cen[:, 0] < g.a + 0.002)
        W[under] *= sc.scar_factor
    hfn = scalp_robin(hm.geom, sc.h_air, sc.h_charger if sc.charging else None, sc.r_charger)
    g0 = hm.geom; tol = 1e-9
    def on_implant(mid):
        r, z = mid[:, 0], mid[:, 1]
        return (((np.abs(z - g0.z_top) < tol) | (np.abs(z - g0.z_bot) < tol)) & (r < g0.a)) | \
               ((np.abs(r - g0.a) < tol) & (z > g0.z_bot) & (z < g0.z_top))
    S = AxiPennes(pts, tris, k, W, hfn, verbose=False, split_fn=on_implant)
    E = S.pts[S.edges].mean(1); se = S.split_edges
    rr = np.linspace(0, g0.a, g0.n_ring + 1)
    surf, surf_info = [], []
    for face, zf in [("bottom", g0.z_bot), ("top", g0.z_top)]:
        on = se[np.abs(E[se, 1] - zf) < tol]
        for i in range(g0.n_ring):
            surf.append(on[(E[on, 0] > rr[i]) & (E[on, 0] < rr[i + 1])]); surf_info.append((face, 0.5 * (rr[i] + rr[i + 1])))
        surf.append(on); surf_info.append((face, "mean"))
    side = se[np.abs(E[se, 0] - g0.a) < tol]; surf.append(side); surf_info.append(("side", "mean"))
    S.surf, S.surf_info = surf, surf_info
    cells_c = [c[keep] for c in hm.cortex_cells]
    cells_k = [c[keep] for c in hm.contact_cells]
    return S, reg, idx, cells_c, cells_k, pts, tris, rc


def run_case(hm, sc: Scenario, L: Link = Link(), eddy=None, certify=True):
    t0 = time.time()
    g = hm.geom
    S, reg, idx, cells_c, cells_k, pts, tris, rc = tissue_problem(hm, sc)
    out = dict(nt=S.nt, nodes=S.np_)
    q = np.zeros(S.nt)
    imp = reg == IMPLANT
    Vimp = 2 * np.pi * S.vol[imp].sum()
    P_impl = sc.P_elec
    if sc.charging:
        if eddy is None:
            eddy = eddy_fields(hm, L)
        E, A1, A2, M, M_exact = eddy
        ld = link_design(g, L, M)
        I1 = ld["I1_rms"]; I2 = -1j * ld["w"] * M * I1 / (ld["R2"] + ld["RL"])
        A = I1 * A1 + I2 * A2                                 # rms phasor
        pj = E.joule_density(A) * 2                           # joule_density uses |.|^2/2 (peak); rms -> x2
        q_tis = pj[idx]
        P_tis = float((q_tis * 2 * np.pi * S.vol).sum())
        P_impl = sc.P_elec + ld["P_coil2"] + (1 - L.eta_conv) * L.P_load
        q += q_tis
        rho_t = np.array([THERMAL[r]["rho"] if r in THERMAL else 1.0 for r in reg])
        sar = np.where(imp, 0.0, q_tis / rho_t)
        Erms = (E.E_peak_elem(A))[idx]                        # A is rms -> |E| rms (max over quad pts)
        brain = reg == BRAIN
        out.update(link=ld, M=M, M_exact=M_exact, P_tis=P_tis, SAR_peak=float(sar.max()),
                   SAR_peak_region=NAMES[int(reg[np.argmax(sar)])],
                   SAR_head=P_tis / float((2 * np.pi * S.vol * rho_t)[~imp].sum()),
                   E_brain_max=float(Erms[brain].max()), E_max=float(Erms[~imp].max()),
                   H_rx_avg=float(2 * abs(A1[hm.rx_node] * I1 + A2[hm.rx_node] * I2) / hm.pts[hm.rx_node, 0] / MU0),
                   H_rx_from_tx=float(2 * abs(A1[hm.rx_node] * I1) / hm.pts[hm.rx_node, 0] / MU0), sar=sar, Erms=Erms)
    if sc.source == "bottom":
        cen = pts[tris].mean(1)
        lower = imp & (cen[:, 1] < 0.5 * (g.z_bot + g.z_top))
        Vl = 2 * np.pi * S.vol[lower].sum(); q[lower] += P_impl / Vl
    else:
        q[imp] += P_impl / Vimp
    out.update(P_impl=P_impl, Vimp=Vimp)
    th = S.solve(q)
    out["theta"] = th; out["S"] = S; out["reg"] = reg; out["pts"] = pts; out["tris"] = tris
    out["max_nodal_tissue"] = float(th[np.unique(tris[~imp])].max())
    out["max_nodal_brain"] = float(th[np.unique(tris[reg == BRAIN])].max())
    if certify:
        eta, det = S.equilibrate(th, q)
        bc, _ = S.bracket(th, q, cells_c, eta_theta=eta)
        bk, _ = S.bracket(th, q, cells_k, eta_theta=eta)
        bs, _ = S.bracket_line(th, q, S.surf, eta_theta=eta)
        out["br_surface"] = bs; out["surface_info"] = S.surf_info
        isf = int(np.argmax(bs[:, 1]))
        out["surface_peak"] = (float(bs[:, 0].max()), float(bs[:, 1].max()), isf)
        out.update(eta=eta, det={k: v for k, v in det.items() if k not in ("F", "eta_K")}, br_cortex=bc, br_contact=bk)
        ic = int(np.argmax(bc[:, 1])); ik = int(np.argmax(bk[:, 1]))
        out["cortex_peak"] = (float(bc[:, 0].max()), float(bc[:, 1].max()), ic)
        out["contact_peak"] = (float(bk[:, 0].max()), float(bk[:, 1].max()), ik)
    out["time"] = time.time() - t0
    return out


def transient(out, rc, q_on, theta0, t_end, dt, cells=()):
    """Backward-Euler Pennes transient on the same P1 space: (C/dt + A) th^{n+1} = C th^n / dt + f.
    rc = rho*c per triangle.  Returns times and the mean rise of each cell over time."""
    import scipy.sparse as sp, scipy.sparse.linalg as spla
    S = out["S"]
    C = sp.csr_matrix((((rc[:, None, None]) * S.Mr).ravel(),
                       (np.repeat(S.tris, 3, axis=1).ravel(), np.tile(S.tris, (1, 3)).ravel())),
                      shape=(S.np_, S.np_))
    lu = spla.splu((C / dt + S.A).tocsc())
    f = S.load(q_on)
    th = theta0.copy(); ts = [0.0]; hist = [[S.mean(th, c) for c in cells]]
    n = int(round(t_end / dt))
    for i in range(n):
        th = lu.solve(C @ th / dt + f)
        ts.append((i + 1) * dt); hist.append([S.mean(th, c) for c in cells])
    return np.array(ts), np.array(hist), th
