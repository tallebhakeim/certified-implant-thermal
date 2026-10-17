"""Validation against published measurements: Kim, Tathireddy, Normann, Solzbacher, IEEE TNSRE 15(4)
493-501, 2007 (doi 10.1109/TNSRE.2007.908429).  A Utah electrode array with a back-side heater
(4.7 x 5.9 mm heat source, 0.24 mm silicon, 100 spikes 1.5 mm long, 80 um wide) dissipates 0-40 mW
(a) in 1.5 % agarose in a 10 cm x 5 mm dish held in a 37 C water bath, top open to air, and
(b) in the exposed cortex of an anaesthetised cat (about 2 x 2 cm skull opening, dura removed).
An infrared camera gives the mean temperature of the array top surface.  Measured slopes
0.067 (in vitro) and 0.050 (in vivo) K/mW; Fig. 8 points digitised in kim_fig8_digitised.json.

Here the same quantity, the mean rise over the array top surface, is CERTIFIED (two-sided bound on
the exact solution of the stated model) with the axisymmetric solver, the rectangular source being
replaced by a disc of equal area.  The model-form inputs that the paper fixes or omits are varied:
air-side heat transfer (Kim: 5 W/m2/K, free convection only; radiation from the black-painted
surface adds about 6 W/m2/K), the bath contact through the dish wall (Kim: ideal 37 C), the spikes
(absent, or an isotropic mixed layer) and, in vivo, the perfusion.
-> kim_repro_results.json
"""
import sys, json, time
import numpy as np
import gmsh
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.pennes_axi_cert import AxiPennes

MM = 1e-3
A_EQ = np.sqrt(4.7 * 5.9 / np.pi) * MM          # equal-area disc radius, 2.97 mm
T_CHIP, L_SPK = 0.24 * MM, 1.5 * MM
K_SI = 124.0
F_SPK = 100 * (80e-6) ** 2 / (4.7 * 5.9 * MM * MM)   # silicon area fraction of the spike layer


def mesh(R, D, r_open=None, hmin=0.04 * MM, hmax=3 * MM):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("kim")
    o = gmsh.model.occ
    rects = [o.addRectangle(0, -D, 0, R, D), o.addRectangle(0, -T_CHIP, 0, A_EQ, T_CHIP),
             o.addRectangle(0, -T_CHIP - L_SPK, 0, A_EQ, L_SPK)]
    pts = []
    if r_open is not None:
        pts.append(o.addPoint(r_open, 0, 0))
    o.fragment([(2, rects[0])], [(2, r) for r in rects[1:]]); o.synchronize()
    if r_open is not None:
        # split the top line at the opening radius
        top = gmsh.model.getEntitiesInBoundingBox(A_EQ + 1e-7, -1e-9, -1, R + 1e-9, 1e-9, 1, dim=1)
        o.fragment(top, [(0, pts[0])]); o.synchronize()
    near = gmsh.model.getEntitiesInBoundingBox(-1e-9, -T_CHIP - L_SPK - 1e-6, -1, A_EQ + 1e-6, 1e-6, 1, dim=1)
    f = gmsh.model.mesh.field
    f.add("Distance", 1); f.setNumbers(1, "CurvesList", [c[1] for c in near]); f.setNumber(1, "Sampling", 200)
    f.add("Threshold", 2); f.setNumber(2, "InField", 1); f.setNumber(2, "SizeMin", hmin); f.setNumber(2, "SizeMax", hmax)
    f.setNumber(2, "DistMin", 0.3 * MM); f.setNumber(2, "DistMax", 15 * MM); f.setAsBackgroundMesh(2)
    for k in ["MeshSizeExtendFromBoundary", "MeshSizeFromPoints", "MeshSizeFromCurvature"]:
        gmsh.option.setNumber("Mesh." + k, 0)
    gmsh.option.setNumber("Mesh.Algorithm", 6); gmsh.model.mesh.generate(2)
    nt_, nc, _ = gmsh.model.mesh.getNodes(); nc = np.array(nc).reshape(-1, 3)[:, :2]
    idx = {int(t): i for i, t in enumerate(nt_)}
    et, _, en = gmsh.model.mesh.getElements(2)
    tri = np.vectorize(idx.get)(np.array(en[list(et).index(2)], int).reshape(-1, 3))
    gmsh.finalize()
    used = np.unique(tri); rm = -np.ones(len(nc), int); rm[used] = np.arange(len(used))
    p = nc[used]; p[np.abs(p[:, 0]) < 1e-12, 0] = 0.0
    return p, rm[tri]


def case(setup, h_air, h_bath, spikes, W=0.0, k_med=0.6, h_cover=4.6, hmin=0.04 * MM, hmax=3 * MM):
    if setup == "vitro":
        R, D, r_open = 50 * MM, 5 * MM, None
    else:
        R, D, r_open = 50 * MM, 50 * MM, np.sqrt(4e-4 / np.pi)       # 2 x 2 cm opening -> 11.3 mm
    pts, tris = mesh(R, D, r_open, hmin, hmax)
    cen = pts[tris].mean(1)
    chip = (cen[:, 0] < A_EQ) & (cen[:, 1] > -T_CHIP)
    spk = (cen[:, 0] < A_EQ) & (cen[:, 1] < -T_CHIP) & (cen[:, 1] > -T_CHIP - L_SPK)
    k = np.full(len(tris), k_med); Wv = np.full(len(tris), W)
    k[chip] = K_SI; Wv[chip] = 0.0
    kz = k.copy()
    if spikes == "mixed":                                             # isotropic mixture (over-conducts laterally)
        k[spk] = kz[spk] = F_SPK * K_SI + (1 - F_SPK) * k_med
    elif spikes == "ortho":                                           # homogenised rods: parallel axially,
        kz[spk] = F_SPK * K_SI + (1 - F_SPK) * k_med                  # Rayleigh (conducting cylinders) radially
        k[spk] = k_med * (1 + F_SPK) / (1 - F_SPK)
    tol = 1e-9

    def hfn(mid):
        h = np.zeros(len(mid))
        top = np.abs(mid[:, 1]) < tol
        if r_open is None:
            h[top] = h_air
        else:
            h[top & (mid[:, 0] < r_open)] = h_air; h[top & (mid[:, 0] > r_open)] = h_cover
        h[~top] = h_bath                                              # bottom and side: bath / deep tissue
        return h
    S = AxiPennes(pts, tris, k, Wv, hfn, verbose=False, kz=kz)
    P = 1e-3                                                          # 1 mW: the brackets scale linearly
    q = np.where(chip, P / (2 * np.pi * S.vol[chip].sum()), 0.0)
    th = S.solve(q)
    E = S.pts[S.edges].mean(1)
    seg = np.where(S.robin & (np.abs(E[:, 1]) < tol) & (E[:, 0] < A_EQ))[0]
    br, eta = S.bracket_boundary(th, q, [seg])
    lo, up = br[0, 0], br[0, 1]
    return dict(setup=setup, h_air=h_air, h_bath=h_bath, spikes=spikes, W=W, k_med=k_med, nt=S.nt,
                slope_lo=float(lo), slope_up=float(up), slope_p1=float(br[0, 2]))


if __name__ == "__main__":
    t0 = time.time(); out = {"meta": dict(A_EQ=A_EQ, F_SPK=F_SPK)}
    conv = []
    for hmin, hmax in [(0.16 * MM, 6 * MM), (0.08 * MM, 4 * MM), (0.04 * MM, 3 * MM), (0.02 * MM, 2 * MM)]:
        r = case("vitro", 5.0, 1e5, "ortho", hmin=hmin, hmax=hmax); conv.append(r)
        print(f"conv nt={r['nt']:7d} slope [{r['slope_lo']:.5f}, {r['slope_up']:.5f}] K/mW", flush=True)
    out["convergence_vitro"] = conv
    rows = []
    for sp in ["ortho", "none", "mixed"]:
        for h_air in [5.0, 10.0, 15.0]:
            for h_bath in [1e5, 300.0, 100.0]:
                r = case("vitro", h_air, h_bath, sp); rows.append(r)
                print(f"vitro spikes {sp:5s} h_air {h_air:4.0f} h_bath {h_bath:8.0f}: [{r['slope_lo']:.4f}, {r['slope_up']:.4f}] K/mW", flush=True)
    out["vitro"] = rows
    rows = []
    RHO_B, C_B = 1060.0, 3840.0                                      # Kim Table I blood values
    for perf, lab in [(0.0097, "Kim Table I (0.0097 /s)"), (412 * 1041e-6 / 60, "IT'IS min (412 mL/min/kg)"),
                      (976 * 1041e-6 / 60, "IT'IS max (976 mL/min/kg)")]:
        W = RHO_B * C_B * perf
        for sp in ["ortho", "none", "mixed"]:
            for h_air in [5.0, 10.0, 15.0]:
                r = case("vivo", h_air, 1e5, sp, W=W, k_med=0.528); r["perf_label"] = lab; rows.append(r)
                print(f"vivo {lab:26s} W {W:7.0f} spikes {sp:5s} h_air {h_air:4.0f}: [{r['slope_lo']:.4f}, {r['slope_up']:.4f}] K/mW", flush=True)
    out["vivo"] = rows
    out["measured"] = dict(vitro=0.067, vivo=0.050, digitised=json.load(open("kim_fig8_digitised.json")))
    json.dump(out, open("kim_repro_results.json", "w"), indent=1)
    print(f"done in {time.time()-t0:.0f}s")
