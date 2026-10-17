"""Orthotropic check: 1D layered problems in which only one conductivity component acts.
Slab (solution in z): k_r set to 7 k_z must not change the exact value; radial (solution in r): k_z = 7 k_r."""
import numpy as np, sys
from scipy.integrate import quad
from bench_axi import mesh_rects, slab_exact, radial_exact
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.pennes_axi_cert import AxiPennes
k = np.array([2.0, 0.51, 0.57]); W = np.array([0.0, 3.7e4, 0.0]); q = 2.0e5; hR = 10.0
z1, z2, L, Rc = 0.004, 0.012, 0.015, 0.006
thB = slab_exact(z1, z2, L, k, W, q, hR); exB = quad(thB, 0.004, 0.005)[0] / 0.001
a, b, R, H = 0.004, 0.012, 0.015, 0.006
thA = radial_exact(a, b, R, k, W, q, hR); exA = quad(lambda r: thA(r) * r, 0.004, 0.005)[0] / ((0.005**2 - 0.004**2) / 2)
for hm in [0.75e-3, 0.375e-3, 0.1875e-3]:
    pts, tris = mesh_rects([(0, 0, Rc, z1), (0, z1, Rc, z2), (0, z2, Rc, L), (0, 0.004, Rc, 0.005)], hm)
    cen = pts[tris].mean(1); reg = np.where(cen[:, 1] < z1, 0, np.where(cen[:, 1] < z2, 1, 2))
    S = AxiPennes(pts, tris, 7 * k[reg], W[reg], lambda m: np.where(np.abs(m[:, 1] - L) < 1e-9, hR, 0.0), verbose=False, kz=k[reg])
    qq = np.where(reg == 0, q, 0.0); t = S.solve(qq)
    bB, _ = S.bracket(t, qq, [(cen[:, 1] > 0.004) & (cen[:, 1] < 0.005)])
    pts, tris = mesh_rects([(0, 0, a, H), (a, 0, b, H), (b, 0, R, H), (0.004, 0, 0.005, H)], hm)
    cen = pts[tris].mean(1); reg = np.where(cen[:, 0] < a, 0, np.where(cen[:, 0] < b, 1, 2))
    S = AxiPennes(pts, tris, k[reg], W[reg], lambda m: np.where(np.abs(m[:, 0] - R) < 1e-9, hR, 0.0), verbose=False, kz=7 * k[reg])
    qq = np.where(reg == 0, q, 0.0); t = S.solve(qq)
    bA, _ = S.bracket(t, qq, [(cen[:, 0] > 0.004) & (cen[:, 0] < 0.005)])
    print(f"h={hm*1e3:.3f}  slab k_r=7k_z: {exB:.6f} in [{bB[0,0]:.6f},{bB[0,1]:.6f}] {bB[0,0]<=exB<=bB[0,1]}   "
          f"radial k_z=7k_r: {exA:.6f} in [{bA[0,0]:.6f},{bA[0,1]:.6f}] {bA[0,0]<=exA<=bA[0,1]}")
