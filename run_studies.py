"""Convergence, sensitivity, cell size and transient studies -> results_v2.npz / results_v2.json"""
import json, time, numpy as np
from implant_v2_core import *

RES = {}
# ---------------- mesh convergence (baseline idle + charging)
conv = []
for hmin, hmax in [(0.6e-3, 6e-3), (0.3e-3, 4e-3), (0.15e-3, 2.5e-3), (0.075e-3, 1.5e-3), (0.0375e-3, 1.0e-3)]:
    t = time.time(); hm = build(hmin=hmin, hmax=hmax); tm = time.time() - t
    t = time.time(); ed = eddy_fields(hm, Link()); te = time.time() - t
    for name, sc in [("idle", Scenario()), ("charging", Scenario(charging=True))]:
        o = run_case(hm, sc, eddy=ed)
        row = dict(level=hmin, hmax=hmax, case=name, nt=o["nt"], nodes=o["nodes"], eta=o["eta"],
                   cortex=o["cortex_peak"][:2], contact=o["contact_peak"][:2], surface=o["surface_peak"][:2], isurf=o["surface_peak"][2], icort=o["cortex_peak"][2],
                   icont=o["contact_peak"][2], nodal_brain=o["max_nodal_brain"], nodal_tissue=o["max_nodal_tissue"],
                   t_solve=o["time"], t_mesh=tm, t_eddy=te, P_impl=o["P_impl"])
        if sc.charging:
            l = o["link"]
            row.update(P_tis=o["P_tis"], SAR_peak=o["SAR_peak"], SAR_region=o["SAR_peak_region"], SAR_head=o["SAR_head"],
                       E_brain=o["E_brain_max"], E_max=o["E_max"], M=o["M"], M_exact=o["M_exact"], k=l["k"],
                       eta_link=l["eta_link"], I1=l["I1_rms"], I2=l["I2_rms"], R2=l["R2"], RL=l["RL"], Pc2=l["P_coil2"],
                       Pin=l["P_in"], L1=l["L1"], L2=l["L2"], R1=l["R1"], H_tx=o["H_rx_from_tx"], fom=l["fom"])
        conv.append(row)
        print(name, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in row.items() if k in ("nt", "eta", "cortex", "contact", "t_solve")}, flush=True)
    if hmin == 0.15e-3:
        HM, ED = hm, ed
RES["convergence"] = conv

# ---------------- sensitivity (certified brackets at the 0.15 mm level, charging and idle)
base = dict(charging=True)
cases = [
    ("baseline", {}, {}),
    ("perf brain 412 (IT'IS min)", dict(thermal_over={BRAIN: {"perf": 412}}), {}),
    ("perf brain 976 (IT'IS max)", dict(thermal_over={BRAIN: {"perf": 976}}), {}),
    ("perf brain x0.5 (280)", dict(thermal_over={BRAIN: {"perf": 280}}), {}),
    ("scar 2 mm, perf x0.2", dict(scar=0.002, scar_factor=0.2), {}),
    ("scar 2 mm, perf 0", dict(scar=0.002, scar_factor=0.0), {}),
    ("scalp perf x0.5", dict(thermal_over={SCALP: {"perf": 53}}), {}),
    ("h_air 5", dict(h_air=5.0), {}),
    ("h_air 20", dict(h_air=20.0), {}),
    ("charger h 10 (not insulating)", dict(h_charger=10.0), {}),
    ("charger footprint 45 mm", dict(r_charger=0.045), {}),
    ("k implant 0.5", dict(thermal_over={IMPLANT: {"k": 0.5}}), {}),
    ("k implant 20", dict(thermal_over={IMPLANT: {"k": 20.0}}), {}),
    ("heat in lower half", dict(source="bottom"), {}),
    ("eta_conv 0.40", {}, dict(eta_conv=0.40)),
    ("eta_conv 0.70", {}, dict(eta_conv=0.70)),
    ("Q2 15", {}, dict(Q2=15.0)),
    ("Q2 60", {}, dict(Q2=60.0)),
    ("P_load 150 mW", {}, dict(P_load=0.150)),
]
sens = []
for name, sk, lk in cases:
    sc = Scenario(**{**base, **sk}); L = Link(**lk)
    o = run_case(HM, sc, L, eddy=ED)
    sens.append(dict(name=name, P_impl=o["P_impl"], P_tis=o["P_tis"], cortex=o["cortex_peak"][:2], contact=o["contact_peak"][:2], surface=o["surface_peak"][:2], isurf=o["surface_peak"][2],
                     icont=o["contact_peak"][2], nodal_brain=o["max_nodal_brain"]))
    print(f"{name:32s} Pimpl {o['P_impl']*1e3:5.1f} mW cortex [{o['cortex_peak'][0]:.3f},{o['cortex_peak'][1]:.3f}] contact [{o['contact_peak'][0]:.3f},{o['contact_peak'][1]:.3f}] c{o['contact_peak'][2]}", flush=True)
# geometry: implant protrusion (gap)
for prot in [0.001, 0.002]:
    hm2 = build(HeadGeom(protrusion=prot), hmin=0.15e-3, hmax=2.5e-3); ed2 = eddy_fields(hm2, Link())
    o = run_case(hm2, Scenario(charging=True), eddy=ed2)
    nm = f"gap {hm2.geom.gap*1e3:.2f} mm (protrusion {prot*1e3:.0f} mm)"
    sens.append(dict(name=nm, P_impl=o["P_impl"], P_tis=o["P_tis"], cortex=o["cortex_peak"][:2], contact=o["contact_peak"][:2], surface=o["surface_peak"][:2], isurf=o["surface_peak"][2],
                     icont=o["contact_peak"][2], nodal_brain=o["max_nodal_brain"]))
    print(nm, o["cortex_peak"], o["contact_peak"], flush=True)
RES["sensitivity"] = sens

# ---------------- cell-size study (cortex cell depth = arc)
cs = []
for d in [2e-3, 1e-3, 0.5e-3, 0.25e-3]:
    g = HeadGeom(d_cortex=d, ds_cortex=d, s_cortex_max=max(10e-3, 10 * d))
    hm3 = build(g, hmin=min(0.15e-3, d / 4), hmax=2.5e-3); ed3 = eddy_fields(hm3, Link())
    o = run_case(hm3, Scenario(charging=True), eddy=ed3)
    cs.append(dict(d=d, cortex=o["cortex_peak"][:2], nodal_brain=o["max_nodal_brain"], nt=o["nt"], surface=o["surface_peak"][:2]))
    print("cell", d, o["cortex_peak"], o["max_nodal_brain"], o["nt"], flush=True)
RES["cellsize"] = cs

# ---------------- transient: idle steady state -> charging for 2 h -> idle 1 h
o_idle = run_case(HM, Scenario(), eddy=ED, certify=False)
o_ch = run_case(HM, Scenario(charging=True), eddy=ED, certify=False)
S, reg = o_ch["S"], o_ch["reg"]
_, _, _, cells_c, cells_k, *_ , rc = tissue_problem(HM, Scenario(charging=True))
q_ch = S.lu.solve  # placeholder to keep namespace
# rebuild q for the charging case (same as run_case)
imp = reg == IMPLANT
E, A1, A2, M, M_exact = ED; ld = link_design(HM.geom, Link(), M)
I1 = ld["I1_rms"]; I2 = -1j * ld["w"] * M * I1 / (ld["R2"] + ld["RL"])
keep = HM.reg != AIR; idx = np.where(keep)[0]
qt = (E.joule_density(I1 * A1 + I2 * A2) * 2)[idx]
q_on = qt.copy(); q_on[imp] += o_ch["P_impl"] / o_ch["Vimp"]
q_off = np.zeros(S.nt); q_off[imp] += 0.025 / o_ch["Vimp"]
sel = [cells_c[0], cells_k[18], cells_k[0]]
# idle steady state solved on the charging-BC operator is not identical (Robin differs); start from the
# idle field and use the charging operator, which is the physical sequence (charger placed at t = 0)
t1, h1, th1 = transient(o_ch, rc, q_on, o_idle["theta"], 7200.0, 20.0, sel)
t2, h2, _ = transient(o_idle, rc, q_off, th1, 3600.0, 20.0, sel)
RES["transient"] = dict(t=np.r_[t1, 7200 + t2[1:]].tolist(), cortex=np.r_[h1[:, 0], h2[1:, 0]].tolist(),
                        contact_top=np.r_[h1[:, 1], h2[1:, 1]].tolist(), contact_bottom=np.r_[h1[:, 2], h2[1:, 2]].tolist(),
                        steady_charging_cortex=S.mean(o_ch["theta"], cells_c[0]), steady_charging_top=S.mean(o_ch["theta"], cells_k[18]))
# dt check
t1b, h1b, _ = transient(o_ch, rc, q_on, o_idle["theta"], 7200.0, 5.0, sel)
RES["transient"]["dt_check"] = float(np.abs(h1b[-1] - h1[-1]).max())
print("transient end", h1[-1], "steady", RES["transient"]["steady_charging_cortex"], RES["transient"]["steady_charging_top"], "dt check", RES["transient"]["dt_check"])

# ---------------- baseline fields for figures
o_ch = run_case(HM, Scenario(charging=True), eddy=ED)
o_id = run_case(HM, Scenario(), eddy=ED)
np.savez("fields_v2.npz", pts=o_ch["pts"], tris=o_ch["tris"], reg=o_ch["reg"], th_ch=o_ch["theta"], th_id=o_id["theta"],
         sar=o_ch["sar"], Erms=o_ch["Erms"], br_cortex_ch=o_ch["br_cortex"], br_contact_ch=o_ch["br_contact"],
         br_cortex_id=o_id["br_cortex"], br_contact_id=o_id["br_contact"], br_surf_ch=o_ch["br_surface"], br_surf_id=o_id["br_surface"],
         surf_info=np.array([f"{a}:{b}" for a, b in o_ch["surface_info"]]), cortex_s=HM.cortex_s,
         contact_info=np.array([f"{a}:{b}" for a, b in HM.contact_info]),
         geom=np.array([HM.geom.R_brain, HM.geom.R_csf, HM.geom.R_skull, HM.geom.R_scalp, HM.geom.a, HM.geom.z_bot, HM.geom.z_top]))
RES["baseline"] = dict(charging=dict(det=o_ch["det"], eta=o_ch["eta"]), idle=dict(det=o_id["det"], eta=o_id["eta"]))
json.dump(RES, open("results_v2.json", "w"), indent=1, default=lambda x: x.tolist() if hasattr(x, "tolist") else str(x))
print("saved")
