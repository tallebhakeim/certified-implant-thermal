"""Analytic benchmarks for the certified axisymmetric Pennes bracket (Article 9, v2).

A: radial (cylindrical) layering, solution in r only (I0/K0 and log r), tests the axis and the
   1/r part of the weighted divergence.  B: axial slab layering, solution in z only (cosh/sinh).
Both domains are rectangles in (r,z) so the mesh represents the geometry EXACTLY: the bracket
must contain the analytic cell mean on every mesh.
"""
import sys, time
import numpy as np
import gmsh
from scipy.special import iv, kv
from scipy.integrate import quad
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.pennes_axi_cert import AxiPennes


def mesh_rects(rects, h, hmin=None, refine_pt=None):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("b")
    tags = [gmsh.model.occ.addRectangle(x0, y0, 0, x1 - x0, y1 - y0) for (x0, y0, x1, y1) in rects]
    gmsh.model.occ.fragment([(2, tags[0])], [(2, t) for t in tags[1:]]); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.MeshSizeMax", h); gmsh.option.setNumber("Mesh.MeshSizeMin", h / 3)
    gmsh.option.setNumber("Mesh.Algorithm", 6)
    gmsh.model.mesh.generate(2)
    nt_, nc, _ = gmsh.model.mesh.getNodes(); nc = np.array(nc).reshape(-1, 3)[:, :2]
    idx = {int(t): i for i, t in enumerate(nt_)}
    et, _, en = gmsh.model.mesh.getElements(2)
    tri = np.vectorize(idx.get)(np.array(en[list(et).index(2)], int).reshape(-1, 3))
    gmsh.finalize()
    used = np.unique(tri); remap = -np.ones(len(nc), int); remap[used] = np.arange(len(used))
    return nc[used], remap[tri]


def radial_exact(a, b, R, k, W, q, h):
    """Layers [0,a],[a,b],[b,R]; W[0]=0 with source q, W[1]>0, W[2]=0. Robin at R."""
    m = np.sqrt(W[1] / k[1])
    # unknowns: C0 (region0 const), A1,B1 (region1 I0,K0), C2,D2 (region2: C + D ln r)
    th0 = lambda r, C0: -q * r**2 / (4 * k[0]) + C0
    M = np.zeros((5, 5)); rhs = np.zeros(5)
    # r=a continuity theta: th0(a) = A I0(ma)+B K0(ma)
    M[0] = [1, -iv(0, m*a), -kv(0, m*a), 0, 0]; rhs[0] = q*a**2/(4*k[0])
    # flux at a: k0 th0' = k1 (A m I1 - B m K1)
    M[1] = [0, -k[1]*m*iv(1, m*a), k[1]*m*kv(1, m*a), 0, 0]; rhs[1] = q*a/2
    # r=b: A I0 + B K0 = C + D ln b
    M[2] = [0, iv(0, m*b), kv(0, m*b), -1, -np.log(b)]
    # flux at b: k1 (A m I1 - B m K1) = k2 D / b
    M[3] = [0, k[1]*m*iv(1, m*b), -k[1]*m*kv(1, m*b), 0, -k[2]/b]
    # Robin at R: -k2 D/R = h (C + D ln R)
    M[4] = [0, 0, 0, h, k[2]/R + h*np.log(R)]
    C0, A1, B1, C2, D2 = np.linalg.solve(M, rhs)
    def th(r):
        r = np.asarray(r, float)
        return np.where(r < a, -q*r**2/(4*k[0]) + C0,
               np.where(r < b, A1*iv(0, m*r) + B1*kv(0, m*np.maximum(r, 1e-30)), C2 + D2*np.log(np.maximum(r, 1e-30))))
    return th


def slab_exact(z1, z2, L, k, W, q, h):
    """Layers z in [0,z1] (W=0, source q, adiabatic at 0), [z1,z2] W>0, [z2,L] W=0, Robin at L."""
    m = np.sqrt(W[1] / k[1])
    # region0: -q z^2/(2k0)+C0 ; region1: A cosh(m z)+B sinh(m z); region2: C+D z
    M = np.zeros((5, 5)); rhs = np.zeros(5)
    M[0] = [1, -np.cosh(m*z1), -np.sinh(m*z1), 0, 0]; rhs[0] = q*z1**2/(2*k[0])
    M[1] = [0, -k[1]*m*np.sinh(m*z1), -k[1]*m*np.cosh(m*z1), 0, 0]; rhs[1] = q*z1
    M[2] = [0, np.cosh(m*z2), np.sinh(m*z2), -1, -z2]
    M[3] = [0, k[1]*m*np.sinh(m*z2), k[1]*m*np.cosh(m*z2), 0, -k[2]]
    M[4] = [0, 0, 0, h, k[2] + h*L]
    C0, A, B, C, D = np.linalg.solve(M, rhs)
    return lambda z: np.where(z < z1, -q*z**2/(2*k[0]) + C0,
                     np.where(z < z2, A*np.cosh(m*z) + B*np.sinh(m*z), C + D*z))


BENCH = {'A': [], 'B': []}


def run():
    k = [2.0, 0.51, 0.57]; W = [0.0, 3.7e4, 0.0]; q = 2.0e5; hR = 10.0
    print("=== Benchmark A: radial layering (axis + 1/r) ===")
    a, b, R, H = 0.004, 0.012, 0.015, 0.006
    thA = radial_exact(a, b, R, k, W, q, hR)
    cellsA = [(0.0, 0.002), (0.004, 0.005), (0.011, 0.012), (0.013, 0.015)]
    exactA = [quad(lambda r: thA(r)*r, r1, r2, points=[a, b], limit=200)[0] / ((r2**2 - r1**2)/2) for r1, r2 in cellsA]
    rows = []
    for hm in [1.5e-3, 0.75e-3, 0.375e-3, 0.1875e-3, 0.09375e-3]:
        rects = [(0, 0, a, H), (a, 0, b, H), (b, 0, R, H)] + []
        pts, tris = mesh_rects(rects + [(c0, 0, c1, H) for c0, c1 in cellsA], hm)
        cen = pts[tris].mean(1)
        reg = np.where(cen[:, 0] < a, 0, np.where(cen[:, 0] < b, 1, 2))
        kk = np.array(k)[reg]; WW = np.array(W)[reg]; qq = np.where(reg == 0, q, 0.0)
        hfn = lambda mid: np.where(np.abs(mid[:, 0] - R) < 1e-9, hR, 0.0)
        t0 = time.time()
        S = AxiPennes(pts, tris, kk, WW, hfn, verbose=False)
        th = S.solve(qq)
        masks = [(cen[:, 0] > c0) & (cen[:, 0] < c1) for c0, c1 in cellsA]
        br, eta = S.bracket(th, qq, masks)
        ok = all(lo <= ex <= up for (lo, up, *_), ex in zip(br, exactA))
        w = max((up - lo) / ex for (lo, up, *_), ex in zip(br, exactA))
        rows.append((hm, S.nt, eta, w, ok, time.time() - t0))
        BENCH['A'].append(dict(h=hm, nt=S.nt, eta=eta, width=w, ok=ok, cells=[list(map(float, b[:3])) for b in br], exact=exactA))
        print(f"  h={hm*1e3:.3f} mm nt={S.nt:6d} eta={eta:.3e}  max rel width {100*w:.3f}%  all contain exact: {ok}  ({time.time()-t0:.1f}s)")
        for (lo, up, Qh, _), ex in zip(br, exactA):
            print(f"      exact {ex:.6f}  in [{lo:.6f}, {up:.6f}]  (P1 {Qh:.6f})")
    print("=== Benchmark B: axial slab (Robin on top) ===")
    z1, z2, L, Rc = 0.004, 0.012, 0.015, 0.006
    thB = slab_exact(z1, z2, L, k, W, q, hR)
    cellsB = [(0.0, 0.001), (0.004, 0.005), (0.011, 0.012), (0.014, 0.015)]
    exactB = [quad(thB, c0, c1, points=[z1, z2])[0] / (c1 - c0) for c0, c1 in cellsB]
    for hm in [1.5e-3, 0.75e-3, 0.375e-3, 0.1875e-3, 0.09375e-3]:
        pts, tris = mesh_rects([(0, 0, Rc, z1), (0, z1, Rc, z2), (0, z2, Rc, L)] + [(0, c0, Rc, c1) for c0, c1 in cellsB], hm)
        cen = pts[tris].mean(1)
        reg = np.where(cen[:, 1] < z1, 0, np.where(cen[:, 1] < z2, 1, 2))
        kk = np.array(k)[reg]; WW = np.array(W)[reg]; qq = np.where(reg == 0, q, 0.0)
        hfn = lambda mid: np.where(np.abs(mid[:, 1] - L) < 1e-9, hR, 0.0)
        S = AxiPennes(pts, tris, kk, WW, hfn, verbose=False)
        th = S.solve(qq)
        masks = [(cen[:, 1] > c0) & (cen[:, 1] < c1) for c0, c1 in cellsB]
        br, eta = S.bracket(th, qq, masks)
        ok = all(lo <= ex <= up for (lo, up, *_), ex in zip(br, exactB))
        w = max((up - lo) / ex for (lo, up, *_), ex in zip(br, exactB))
        print(f"  h={hm*1e3:.3f} mm nt={S.nt:6d} eta={eta:.3e}  max rel width {100*w:.3f}%  all contain exact: {ok}")
        BENCH['B'].append(dict(h=hm, nt=S.nt, eta=eta, width=w, ok=ok, cells=[list(map(float, b[:3])) for b in br], exact=exactB))
        for (lo, up, Qh, _), ex in zip(br, exactB):
            print(f"      exact {ex:.6f}  in [{lo:.6f}, {up:.6f}]  (P1 {Qh:.6f})")


if __name__ == "__main__":
    import json
    run()
    json.dump(BENCH, open("bench_results.json", "w"), indent=1, default=float)
