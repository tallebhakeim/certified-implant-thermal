"""Benchmark of the interface-mean bracket (split edges + line-source adjoint): slab case of bench_axi,
quantity = mean of the exact rise on the interface z = z1 (all r), analytic value theta(z1)."""
import numpy as np
from bench_axi import mesh_rects, slab_exact
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.pennes_axi_cert import AxiPennes
k = [2.0, 0.51, 0.57]; W = [0.0, 3.7e4, 0.0]; q = 2.0e5; hR = 10.0
z1, z2, L, Rc = 0.004, 0.012, 0.015, 0.006
th = slab_exact(z1, z2, L, k, W, q, hR); ex = float(th(np.array(z1 - 1e-12)))
ex2 = float(th(np.array(z2 + 1e-12)))
for hm in [1.5e-3, 0.75e-3, 0.375e-3, 0.1875e-3]:
    pts, tris = mesh_rects([(0, 0, Rc, z1), (0, z1, Rc, z2), (0, z2, Rc, L)], hm)
    cen = pts[tris].mean(1)
    reg = np.where(cen[:, 1] < z1, 0, np.where(cen[:, 1] < z2, 1, 2))
    S = AxiPennes(pts, tris, np.array(k)[reg], np.array(W)[reg],
                  lambda mid: np.where(np.abs(mid[:, 1] - L) < 1e-9, hR, 0.0), verbose=False,
                  split_fn=lambda mid: (np.abs(mid[:, 1] - z1) < 1e-9) | (np.abs(mid[:, 1] - z2) < 1e-9))
    qq = np.where(reg == 0, q, 0.0); t = S.solve(qq)
    E = S.pts[S.edges].mean(1)
    seg1 = [e for e in S.split_edges if abs(E[e, 1] - z1) < 1e-9]
    seg2 = [e for e in S.split_edges if abs(E[e, 1] - z2) < 1e-9 and E[e, 0] < 0.003]
    br, eta = S.bracket_line(t, qq, [seg1, seg2])
    print(f"h={hm*1e3:.3f} exact {ex:.6f} in [{br[0,0]:.6f},{br[0,1]:.6f}] {br[0,0]<=ex<=br[0,1]} | "
          f"exact {ex2:.6f} in [{br[1,0]:.6f},{br[1,1]:.6f}] {br[1,0]<=ex2<=br[1,1]}")
