"""Independent verification: full 3D Cartesian P1 tetrahedral Pennes solve of the same head + implant
(gmsh 3D OCC geometry, DGM-engine 3D assembly, AMG-preconditioned CG), compared with the certified
axisymmetric brackets.  Implant heat only (uniform), so no field mapping between the two codes."""
import sys, time, json
import numpy as np, scipy.sparse as sp, pyamg, gmsh
from types import SimpleNamespace
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dgm.primal3d import assemble_primal_3d, element_gradients
from certex.implant_axi import HeadGeom, THERMAL, perfusion_W, SCALP, SKULL, CSF, BRAIN, IMPLANT
from implant_v2_core import build, run_case, Scenario, tissue_problem

g = HeadGeom()
def mesh3d(hmin, hmax):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("h3")
    o = gmsh.model.occ
    vols = [o.addSphere(0, 0, 0, R) for R in [g.R_scalp, g.R_skull, g.R_csf, g.R_brain, g.R_brain - g.d_cortex]]
    cyl = o.addCylinder(0, 0, g.z_bot, 0, 0, g.t, g.a)
    ph = g.ds_cortex / g.R_brain; H = g.R_brain + 0.002
    z0 = g.R_brain - 0.002; cone = o.addCone(0, 0, z0, 0, 0, H - z0, z0 * np.tan(ph), H * np.tan(ph))
    o.fragment([(3, vols[0])], [(3, v) for v in vols[1:]] + [(3, cyl), (3, cone)]); o.synchronize()
    near = gmsh.model.getEntitiesInBoundingBox(-g.a - 0.004, -g.a - 0.004, g.R_brain - 0.004, g.a + 0.004, g.a + 0.004, g.z_top + 0.004, dim=2)
    f = gmsh.model.mesh.field
    f.add("Distance", 1); f.setNumbers(1, "SurfacesList", [s[1] for s in near]); f.setNumber(1, "Sampling", 60)
    f.add("Threshold", 2); f.setNumber(2, "InField", 1); f.setNumber(2, "SizeMin", hmin); f.setNumber(2, "SizeMax", hmax)
    f.setNumber(2, "DistMin", 1.5e-3); f.setNumber(2, "DistMax", 0.03); f.setAsBackgroundMesh(2)
    for k in ["MeshSizeExtendFromBoundary", "MeshSizeFromPoints", "MeshSizeFromCurvature"]: gmsh.option.setNumber("Mesh." + k, 0)
    gmsh.option.setNumber("Mesh.Algorithm3D", 1)
    gmsh.model.mesh.generate(3)
    nt_, nc, _ = gmsh.model.mesh.getNodes(); nc = np.array(nc).reshape(-1, 3)
    idx = {int(t): i for i, t in enumerate(nt_)}
    et, _, en = gmsh.model.mesh.getElements(3)
    tets = np.vectorize(idx.get)(np.array(en[list(et).index(4)], int).reshape(-1, 4))
    et2, _, en2 = gmsh.model.mesh.getElements(2)
    gmsh.finalize()
    return nc, tets


def solve3d(hmin, hmax, P_impl, h_out=10.0, h_foot=None, r_foot=0.03):
    t0 = time.time()
    X, T = mesh3d(hmin, hmax)
    cen = X[T].mean(1); rho = np.linalg.norm(cen, axis=1); rr = np.hypot(cen[:, 0], cen[:, 1])
    reg = np.full(len(T), SCALP); reg[rho < g.R_skull] = SKULL; reg[rho < g.R_csf] = CSF; reg[rho < g.R_brain] = BRAIN
    imp = (rr < g.a) & (cen[:, 2] > g.z_bot) & (cen[:, 2] < g.z_top); reg[imp] = IMPLANT
    k = np.array([THERMAL[r]["k"] for r in reg]); W = np.array([perfusion_W(THERMAL[r]["perf"], THERMAL[r]["rho"]) for r in reg])
    m = SimpleNamespace(points=X, tets=T, nt=len(T), np=len(X))
    K = assemble_primal_3d(m, k)
    _, V = element_gradients(m)
    Mt = (np.ones((4, 4)) + np.eye(4)) / 20.0
    Me = (W * V)[:, None, None] * Mt[None]
    I = np.repeat(T, 4, axis=1).ravel(); J = np.tile(T, (1, 4)).ravel()
    A = K + sp.csr_matrix((Me.ravel(), (I, J)), shape=(len(X), len(X)))
    # boundary faces (outer sphere): faces appearing once
    F = np.sort(np.concatenate([T[:, [1, 2, 3]], T[:, [0, 2, 3]], T[:, [0, 1, 3]], T[:, [0, 1, 2]]]), 1)
    u, c = np.unique(F, axis=0, return_counts=True); bf = u[c == 1]
    Pb = X[bf]; ar = 0.5 * np.linalg.norm(np.cross(Pb[:, 1] - Pb[:, 0], Pb[:, 2] - Pb[:, 0]), axis=1)
    hb = np.full(len(bf), h_out)
    if h_foot is not None:
        cb = Pb.mean(1); hb[(np.hypot(cb[:, 0], cb[:, 1]) < r_foot) & (cb[:, 2] > 0)] = h_foot
    Mb = (np.ones((3, 3)) + np.eye(3)) / 12.0
    Mbe = (hb * ar)[:, None, None] * Mb[None]
    A = A + sp.csr_matrix((Mbe.ravel(), (np.repeat(bf, 3, 1).ravel(), np.tile(bf, (1, 3)).ravel())), shape=A.shape)
    q = np.where(imp, P_impl / V[imp].sum(), 0.0)
    f = np.zeros(len(X)); np.add.at(f, T, (q * V / 4)[:, None])
    ml = pyamg.smoothed_aggregation_solver(A.tocsr(), symmetry="symmetric")
    res = []
    th = ml.solve(f, tol=1e-11, accel="cg", residuals=res, maxiter=500)
    # cortex cell 0 (conformal: shell x cone)
    ph = np.arctan2(rr, cen[:, 2])
    cell0 = (rho > g.R_brain - g.d_cortex) & (rho < g.R_brain) & (ph < g.ds_cortex / g.R_brain)
    thc = th[T].mean(1)
    mean0 = float((thc * V)[cell0].sum() / V[cell0].sum())
    top = np.argmin(np.linalg.norm(X - [0, 0, g.R_brain], axis=1))
    out = dict(nt=len(T), nodes=len(X), cell0=mean0, cell0_vol_mm3=float(V[cell0].sum() * 1e9),
               cell0_vol_exact_mm3=float(2 * np.pi / 3 * (1 - np.cos(g.ds_cortex / g.R_brain)) * (g.R_brain**3 - (g.R_brain - g.d_cortex)**3) * 1e9),
               brain_top_node=float(th[top]), brain_max=float(th[np.unique(T[reg == BRAIN])].max()),
               iters=len(res), relres=float(res[-1] / res[0]), time=time.time() - t0)
    return out


if __name__ == "__main__":
    hm = build(hmin=0.075e-3, hmax=1.5e-3)
    rows = {}
    for name, P, hf in [("idle 25 mW", 0.025, None), ("implant 94.1 mW, adiabatic charger footprint", 0.0941, 0.0)]:
        # axisymmetric certified reference, implant heat only
        sc = Scenario(P_elec=P, charging=False, h_air=10.0)
        if hf is not None:
            sc = Scenario(P_elec=P, charging=False, h_air=10.0)
        S_out = run_case(hm, sc) if hf is None else None
        if hf is not None:
            # same thermal BC as charging (footprint adiabatic) but implant heat only
            from certex.implant_axi import scalp_robin
            import implant_v2_core as C
            sc2 = Scenario(P_elec=P, charging=True); sc2.charging = True
            S, reg, idx, cc, ck, pts, tris, rc = C.tissue_problem(hm, sc2)
            q = np.where(reg == IMPLANT, P / (2 * np.pi * S.vol[reg == IMPLANT].sum()), 0.0)
            th = S.solve(q); br, _ = S.bracket(th, q, [cc[0]])
            ax = (float(br[0, 0]), float(br[0, 1]))
        else:
            ax = S_out["cortex_peak"][:2] if S_out["cortex_peak"][2] == 0 else tuple(S_out["br_cortex"][0][:2])
        rows[name] = dict(axisym_bracket=ax, levels=[])
        for hmin, hmax in [(0.8e-3, 8e-3), (0.5e-3, 6e-3), (0.35e-3, 5e-3)]:
            o = solve3d(hmin, hmax, P, h_foot=hf)
            rows[name]["levels"].append(o)
            print(name, f"axisym [{ax[0]:.4f},{ax[1]:.4f}]", {k: (round(v, 5) if isinstance(v, float) else v) for k, v in o.items()}, flush=True)
    json.dump(rows, open("check3d_results.json", "w"), indent=1)
