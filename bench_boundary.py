"""Benchmark of the outer-surface (Robin) mean bracket: slab case, quantity = mean rise on the cooled top z = L."""
import numpy as np, sys
from bench_axi import mesh_rects, slab_exact
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from certex.pennes_axi_cert import AxiPennes
k = [2.0, 0.51, 0.57]; W = [0.0, 3.7e4, 0.0]; q = 2.0e5; hR = 10.0
z1, z2, L, Rc = 0.004, 0.012, 0.015, 0.006
ex = float(slab_exact(z1, z2, L, k, W, q, hR)(np.array(L)))
for hm in [1.5e-3, 0.75e-3, 0.375e-3, 0.1875e-3]:
    pts, tris = mesh_rects([(0, 0, Rc, z1), (0, z1, Rc, z2), (0, z2, Rc, L)], hm)
    cen = pts[tris].mean(1); reg = np.where(cen[:, 1] < z1, 0, np.where(cen[:, 1] < z2, 1, 2))
    S = AxiPennes(pts, tris, np.array(k)[reg], np.array(W)[reg],
                  lambda mid: np.where(np.abs(mid[:, 1] - L) < 1e-9, hR, 0.0), verbose=False)
    qq = np.where(reg == 0, q, 0.0); t = S.solve(qq)
    E = S.pts[S.edges].mean(1)
    seg = np.where(S.robin & (E[:, 0] < 0.003))[0]
    br, _ = S.bracket_boundary(t, qq, [seg])
    print(f"h={hm*1e3:.3f} mm  exact {ex:.6f} in [{br[0,0]:.6f}, {br[0,1]:.6f}]  {br[0,0] <= ex <= br[0,1]}")
