"""Axisymmetric (r, z) head model with a coin-shaped cortical implant (Article 9, v2).

Four concentric spherical shells (brain, CSF, skull, scalp) and a cylindrical implant set in a
craniectomy on the symmetry axis.  The mesh is conformal to every material interface and to the
two families of averaging cells used as certified quantities of interest:

* cortex cells: the outer 1 mm of brain, cut by rays every `ds_cortex` of arc length up to
  `s_cortex_max`, then one remainder cell;
* contact cells: a `delta_contact` thick tissue layer on the bottom, side and top faces of the
  implant, cut into rings (bottom/top) and bands (side).

An optional air half-disk carries the external charger coil for the eddy-current solve on the
same mesh.  Geometry in metres, origin at the head centre, z axis through the implant centre.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import numpy as np

AIR, SCALP, SKULL, CSF, BRAIN, IMPLANT = 0, 1, 2, 3, 4, 5
NAMES = {AIR: "air", SCALP: "scalp", SKULL: "skull", CSF: "CSF", BRAIN: "brain", IMPLANT: "implant"}


@dataclass
class HeadGeom:
    R_brain: float = 0.075
    R_csf: float = 0.078
    R_skull: float = 0.085
    R_scalp: float = 0.091
    a: float = 0.0115            # implant radius (23 mm diameter)
    t: float = 0.008             # implant thickness
    protrusion: float = 0.0      # extra depth of the implant bottom below the inner table at its rim
    d_cortex: float = 0.001      # cortex cell depth
    ds_cortex: float = 0.001     # cortex cell arc length
    s_cortex_max: float = 0.030
    delta_contact: float = 0.0005
    n_ring: int = 10
    side_band: float = 0.001
    R_air: float = 0.40
    tx: tuple = (0.020, 0.0925)  # charger coil (radius, height)
    rx: tuple = (0.009, None)    # receiver coil (radius, height); None -> implant mid-plane

    @property
    def z_bot(self):
        return float(np.sqrt(self.R_csf ** 2 - self.a ** 2)) - self.protrusion

    @property
    def z_top(self):
        return self.z_bot + self.t

    @property
    def gap(self):
        """Implant-to-cortex gap on the axis (m): bottom face minus cortical surface, > 0 above."""
        return self.z_bot - self.R_brain

    @property
    def rx_pos(self):
        return (self.rx[0], self.rx[1] if self.rx[1] is not None else 0.5 * (self.z_bot + self.z_top))


@dataclass
class HeadMesh:
    pts: np.ndarray
    tris: np.ndarray
    reg: np.ndarray
    cortex_cells: list
    cortex_s: np.ndarray          # arc-length centre of each cortex cell (last = remainder)
    contact_cells: list
    contact_info: list
    geom: HeadGeom
    tx_node: int = -1
    rx_node: int = -1
    extra: dict = field(default_factory=dict)


def build_head_mesh(g: HeadGeom = HeadGeom(), hmin=0.3e-3, hmax=4e-3, with_air=False, verbose=False):
    import gmsh
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 1 if verbose else 0)
    gmsh.model.add("head_axi")
    occ = gmsh.model.occ
    Rout = g.R_air if with_air else g.R_scalp

    def half_disk(R):
        d = occ.addDisk(0, 0, 0, R, R)
        box = occ.addRectangle(0, -1.5 * R, 0, 1.5 * R, 3 * R)
        out, _ = occ.intersect([(2, d)], [(2, box)])
        return out[0][1]

    surfs = [half_disk(R) for R in ([g.R_air] if with_air else []) +
             [g.R_scalp, g.R_skull, g.R_csf, g.R_brain, g.R_brain - g.d_cortex]]
    zb, zt, a, dl = g.z_bot, g.z_top, g.a, g.delta_contact
    rects = [occ.addRectangle(0, zb, 0, a, g.t)]
    rr = np.linspace(0, a, g.n_ring + 1)
    for i in range(g.n_ring):
        rects.append(occ.addRectangle(rr[i], zb - dl, 0, rr[i + 1] - rr[i], dl))
        rects.append(occ.addRectangle(rr[i], zt, 0, rr[i + 1] - rr[i], dl))
    zs = np.arange(zb, zt + 1e-12, g.side_band)
    if zs[-1] < zt - 1e-9: zs = np.r_[zs, zt]
    for j in range(len(zs) - 1):
        rects.append(occ.addRectangle(a, zs[j], 0, dl, zs[j + 1] - zs[j]))
    # cortex rays
    s_edges = np.arange(g.ds_cortex, g.s_cortex_max + 1e-12, g.ds_cortex)
    lines = []
    Ri, Ro = g.R_brain - g.d_cortex, g.R_brain
    for s in s_edges:
        ph = s / Ro
        p1 = occ.addPoint(Ri * np.sin(ph), Ri * np.cos(ph), 0)
        p2 = occ.addPoint(Ro * np.sin(ph), Ro * np.cos(ph), 0)
        lines.append(occ.addLine(p1, p2))
    pts_emb = []
    if with_air:
        pts_emb.append(occ.addPoint(g.tx[0], g.tx[1], 0))
    pts_emb.append(occ.addPoint(*g.rx_pos, 0))
    occ.fragment([(2, surfs[0])], [(2, s) for s in surfs[1:]] + [(2, r) for r in rects] +
                 [(1, l) for l in lines] + [(0, p) for p in pts_emb])
    occ.synchronize()
    # size field: fine near the implant and the cortex under it
    near = gmsh.model.getEntitiesInBoundingBox(-1e-4, Ri - 1e-3 - 1e-4, -1, a + 0.004, zt + dl + 1e-3, 1, dim=1)
    cortex_c = gmsh.model.getEntitiesInBoundingBox(-1e-4, Ri * np.cos(g.s_cortex_max / Ro) - 1e-4, -1,
                                                   Ro * np.sin(g.s_cortex_max / Ro) + 1e-4, Ro + 1e-4, 1, dim=1)
    curves = sorted(set(c[1] for c in near + cortex_c))
    f = gmsh.model.mesh.field
    f.add("Distance", 1); f.setNumbers(1, "CurvesList", curves); f.setNumber(1, "Sampling", 400)
    f.add("Threshold", 2); f.setNumber(2, "InField", 1)
    f.setNumber(2, "SizeMin", hmin); f.setNumber(2, "SizeMax", hmax)
    f.setNumber(2, "DistMin", 1.5e-3); f.setNumber(2, "DistMax", 0.025)
    fields = [2]
    if with_air:
        # coarse in air far away, fine near the Tx wire
        f.add("Distance", 3); f.setNumbers(3, "PointsList", [pts_emb[0]])
        f.add("Threshold", 4); f.setNumber(4, "InField", 3)
        f.setNumber(4, "SizeMin", 0.5e-3); f.setNumber(4, "SizeMax", 0.03)
        f.setNumber(4, "DistMin", 1e-3); f.setNumber(4, "DistMax", 0.1)
        f.add("Distance", 5); f.setNumbers(5, "CurvesList", curves)
        f.add("MathEval", 6)
        f.setString(6, "F", f"{hmax}+0.15*max(0,sqrt(x*x+y*y)-{g.R_scalp})")
        fields += [4, 6]
    f.add("Min", 10); f.setNumbers(10, "FieldsList", fields); f.setAsBackgroundMesh(10)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.Algorithm", 6)
    gmsh.model.mesh.generate(2)
    ntag, nc, _ = gmsh.model.mesh.getNodes(); nc = np.array(nc).reshape(-1, 3)[:, :2]
    idx = {int(t): i for i, t in enumerate(ntag)}
    et, _, en = gmsh.model.mesh.getElements(2)
    tri = np.vectorize(idx.get)(np.array(en[list(et).index(2)], int).reshape(-1, 3))
    gmsh.finalize()
    used = np.unique(tri); remap = -np.ones(len(nc), int); remap[used] = np.arange(len(used))
    pts = nc[used]; tris = remap[tri]
    pts[np.abs(pts[:, 0]) < 1e-12, 0] = 0.0

    cen = pts[tris].mean(1)
    rho = np.hypot(cen[:, 0], cen[:, 1])
    reg = np.full(len(tris), AIR)
    reg[rho < g.R_scalp] = SCALP; reg[rho < g.R_skull] = SKULL
    reg[rho < g.R_csf] = CSF; reg[rho < g.R_brain] = BRAIN
    inimp = (cen[:, 0] < a) & (cen[:, 1] > zb) & (cen[:, 1] < zt)
    reg[inimp] = IMPLANT
    # cortex cells
    ph = np.arctan2(cen[:, 0], cen[:, 1]); s = ph * Ro
    shell = (rho > Ri) & (rho < Ro)
    edges = np.r_[0.0, s_edges]
    cortex = [shell & (s > edges[i]) & (s < edges[i + 1]) for i in range(len(edges) - 1)]
    cortex.append(shell & (s > edges[-1]))
    s_mid = np.r_[0.5 * (edges[:-1] + edges[1:]), np.nan]
    # contact cells
    contact, info = [], []
    for i in range(g.n_ring):
        rin = (cen[:, 0] > rr[i]) & (cen[:, 0] < rr[i + 1])
        contact.append(rin & (cen[:, 1] > zb - dl) & (cen[:, 1] < zb)); info.append(("bottom", 0.5 * (rr[i] + rr[i + 1])))
    for j in range(len(zs) - 1):
        contact.append((cen[:, 0] > a) & (cen[:, 0] < a + dl) & (cen[:, 1] > zs[j]) & (cen[:, 1] < zs[j + 1]))
        info.append(("side", 0.5 * (zs[j] + zs[j + 1])))
    for i in range(g.n_ring):
        rin = (cen[:, 0] > rr[i]) & (cen[:, 0] < rr[i + 1])
        contact.append(rin & (cen[:, 1] > zt) & (cen[:, 1] < zt + dl)); info.append(("top", 0.5 * (rr[i] + rr[i + 1])))
    d = lambda p: int(np.argmin(np.hypot(*(pts - np.asarray(p)).T)))
    hm = HeadMesh(pts, tris, reg, cortex, s_mid, contact, info, g)
    if with_air:
        hm.tx_node = d(g.tx)
    hm.rx_node = d(g.rx_pos)
    return hm


def submesh(hm: HeadMesh, keep):
    """Restrict to triangles `keep` (e.g. tissue + implant) with node renumbering."""
    tris = hm.tris[keep]
    used = np.unique(tris); remap = -np.ones(len(hm.pts), int); remap[used] = np.arange(len(used))
    return hm.pts[used], remap[tris], np.where(keep)[0]


# ---------------------------------------------------------------- tissue properties
# Thermal: IT'IS tissue database v4.1 (density kg/m3, heat capacity J/kg/K, conductivity W/m/K,
# perfusion mL/min/kg).  Blood rho_b = 1050 kg/m3, c_b = 3617 J/kg/K.  Brain = average brain.
RHO_B, C_B = 1050.0, 3617.0
THERMAL = {
    SCALP: dict(rho=1109.0, c=3391.0, k=0.37, perf=106.0),
    SKULL: dict(rho=1908.0, c=1313.0, k=0.32, perf=10.0),
    CSF: dict(rho=1007.0, c=4096.0, k=0.57, perf=0.0),
    BRAIN: dict(rho=1046.0, c=3630.0, k=0.51, perf=559.0),
    IMPLANT: dict(rho=2000.0, c=1000.0, k=2.0, perf=0.0),
}


def perfusion_W(perf_ml_min_kg, rho_t):
    """Pennes coefficient W = rho_b c_b rho_t omega (W/m3/K), omega in mL/min/kg."""
    return RHO_B * C_B * rho_t * perf_ml_min_kg * 1e-6 / 60.0


def thermal_coeffs(reg, overrides=None):
    tab = {k: dict(v) for k, v in THERMAL.items()}
    for key, val in (overrides or {}).items():
        tab[key].update(val)
    k = np.array([tab[r]["k"] for r in reg])
    W = np.array([perfusion_W(tab[r]["perf"], tab[r]["rho"]) for r in reg])
    rc = np.array([tab[r]["rho"] * tab[r]["c"] for r in reg])
    return k, W, rc

# Electrical conductivity at 13.56 MHz (S/m), Gabriel parametric model as computed by the
# IFAC-CNR/webnir tissue-property service (queried 08/10/2026): skin wet 0.384 (scalp, the
# conservative skin entry), bone cortical 0.0455, CSF 2.004, brain grey matter 0.327
# (the conservative brain entry; white matter 0.176).  Implant: non-conducting overmold.
SIGMA_13M56 = {AIR: 0.0, SCALP: 0.384, SKULL: 0.0455, CSF: 2.004, BRAIN: 0.327, IMPLANT: 0.0}


def scalp_robin(g: HeadGeom, h_out, h_foot=None, r_foot=0.0):
    """Robin coefficient on the outer skin; h_foot applies under the charger footprint r < r_foot."""
    def fn(mid):
        h = np.full(len(mid), float(h_out))
        if h_foot is not None:
            h[mid[:, 0] < r_foot] = h_foot
        return h
    return fn
