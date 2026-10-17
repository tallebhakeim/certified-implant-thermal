"""Certified brackets against the error estimates of standard practice -> competing_results.json

For the two safety quantities (hottest cortex cell, hottest implant-face ring), charging case, on the
five meshes of the convergence study:
  * plain P1 value Q(theta_h), the number a conventional FE study reports;
  * dual-weighted-residual (DWR) estimate R(theta_h; z_h), the standard goal-oriented estimator, with no guarantee;
  * grid convergence index (GCI, Roache, Fs = 1.25) from three successive meshes, the usual V&V practice;
  * the certified bracket, which needs one mesh.
Each estimate is checked against the certified bracket of the finest mesh, which contains the exact value.

  python3 compare_competing.py
"""
import json, time, numpy as np
from implant_v2_core import *

LEVELS = [(0.6e-3, 6e-3), (0.3e-3, 4e-3), (0.15e-3, 2.5e-3), (0.075e-3, 1.5e-3), (0.0375e-3, 1.0e-3)]
rows = []
for hmin, hmax in LEVELS:
    hm = build(hmin=hmin, hmax=hmax); ed = eddy_fields(hm, Link())
    sc = Scenario(charging=True)
    t0 = time.time()
    o = run_case(hm, sc, eddy=ed, certify=False)                 # plain FE solve only
    t_plain = time.time() - t0
    S, th = o["S"], o["theta"]
    _, _, _, cells_c, cells_k, *_ = tissue_problem(hm, sc)
    q = np.zeros(S.nt); imp = o["reg"] == IMPLANT
    E, A1, A2, M, _ = ed; ld = link_design(hm.geom, Link(), M)
    I1 = ld["I1_rms"]; I2 = -1j * ld["w"] * M * I1 / (ld["R2"] + ld["RL"])
    keep = hm.reg != AIR; idx = np.where(keep)[0]
    q += (E.joule_density(I1 * A1 + I2 * A2) * 2)[idx]
    q[imp] += o["P_impl"] / o["Vimp"]
    t0 = time.time()
    eta, _ = S.equilibrate(th, q)
    bc, _ = S.bracket(th, q, cells_c, eta_theta=eta)
    bs, _ = S.bracket_line(th, q, S.surf, eta_theta=eta)
    t_cert = time.time() - t0
    ic = int(np.argmax(bc[:, 1])); isf = int(np.argmax(bs[:, 1]))
    nodal = float(th[np.unique(o["tris"][o["reg"] == BRAIN])].max())
    row = dict(hmin=hmin, nt=S.nt, t_plain=t_plain, t_cert=t_cert, nodal_brain=nodal)
    for name, b, i in (("cortex", bc, ic), ("face", bs, isf)):
        lo, up, Qh, _ = b[i]
        row[name] = dict(lo=float(lo), up=float(up), Qh=float(Qh), dwr=float(0.5 * (lo + up) - Qh), idx=i)
    rows.append(row)
    print(f"nt {S.nt:7d}  cortex Qh {row['cortex']['Qh']:.5f} [{row['cortex']['lo']:.5f},{row['cortex']['up']:.5f}]"
          f"  face Qh {row['face']['Qh']:.5f} [{row['face']['lo']:.5f},{row['face']['up']:.5f}]  t {t_plain:.1f}+{t_cert:.1f} s", flush=True)

# GCI on successive triples (Roache 1998; ASME V&V 20): r from the triangle counts, observed order p
def gci(f1, f2, f3, n1, n2, n3, Fs=1.25):
    r21 = (n1 / n2) ** 0.5; r32 = (n2 / n3) ** 0.5          # 2D: h ~ N^(-1/2); f1 = finest
    e21, e32 = f2 - f1, f3 - f2
    if e21 == 0 or e32 / e21 <= 0:
        return dict(p=None, gci=None, note="oscillatory or zero change")
    p = abs(np.log(abs(e32 / e21))) / np.log(r21)            # fixed-point free form for r21 ~ r32
    for _ in range(50):
        s = np.sign(e32 / e21)
        qp = np.log((r21 ** p - s) / (r32 ** p - s))
        p = abs(np.log(abs(e32 / e21)) + qp) / np.log(r21)
    ea = abs(e21 / f1)
    g = Fs * ea / (r21 ** p - 1)
    fext = (r21 ** p * f1 - f2) / (r21 ** p - 1)
    return dict(p=float(p), gci=float(g), band=[float(f1 * (1 - g)), float(f1 * (1 + g))], f_ext=float(fext))

ref = {q: (rows[-1][q]["lo"], rows[-1][q]["up"]) for q in ("cortex", "face")}
out = dict(rows=rows, reference=ref, gci=[], single_mesh=[])
for j in range(len(rows) - 2):
    c, b, a = rows[j], rows[j + 1], rows[j + 2]            # coarse, medium, fine
    for qn in ("cortex", "face"):
        g = gci(a[qn]["Qh"], b[qn]["Qh"], c[qn]["Qh"], a["nt"], b["nt"], c["nt"])
        if g["gci"] is not None:
            lo, up = ref[qn]
            g["contains_exact"] = bool(g["band"][0] <= lo and up <= g["band"][1])
            g["overlaps_exact"] = bool(g["band"][0] <= up and lo <= g["band"][1])
            g["cost_triangles"] = a["nt"] + b["nt"] + c["nt"]
            g["cost_s"] = a["t_plain"] + b["t_plain"] + c["t_plain"]
        g.update(quantity=qn, meshes=[c["nt"], b["nt"], a["nt"]])
        out["gci"].append(g)
        print("GCI", qn, g, flush=True)
for r in rows:
    for qn in ("cortex", "face"):
        lo, up = ref[qn]; d = r[qn]
        out["single_mesh"].append(dict(quantity=qn, nt=r["nt"],
            plain_err_vs_bracket=[float(d["Qh"] - up), float(d["Qh"] - lo)],
            plain_below_exact=bool(d["Qh"] < lo),
            dwr_corrected=float(d["Qh"] + d["dwr"]), dwr_in_ref=bool(lo <= d["Qh"] + d["dwr"] <= up),
            certified=[d["lo"], d["up"]], contains_ref=bool(d["lo"] <= lo and up <= d["up"]),
            nodal_brain=r["nodal_brain"]))
json.dump(out, open("competing_results.json", "w"), indent=1)
print("saved competing_results.json")
