"""Extra certified cases: CSF thickness and a stacked worst case -> appended to results_v2.json"""
import json, numpy as np
from implant_v2_core import *
R = json.load(open("results_v2.json"))
extra = []
def rec(name, hm, sc, L=Link()):
    ed = eddy_fields(hm, L); o = run_case(hm, sc, L, eddy=ed)
    d = dict(name=name, P_impl=o["P_impl"], P_tis=o["P_tis"], cortex=o["cortex_peak"][:2], contact=o["contact_peak"][:2], surface=o["surface_peak"][:2], isurf=o["surface_peak"][2],
             icont=o["contact_peak"][2], nodal_brain=o["max_nodal_brain"], gap=hm.geom.gap)
    print(f"{name:40s} Pimpl {o['P_impl']*1e3:.1f} cortex [{d['cortex'][0]:.3f},{d['cortex'][1]:.3f}] contact [{d['contact'][0]:.3f},{d['contact'][1]:.3f}] c{d['icont']}", flush=True)
    extra.append(d)
for Rb, nm in [(0.0765, "CSF 1.5 mm"), (0.0735, "CSF 4.5 mm")]:
    rec(nm, build(HeadGeom(R_brain=Rb), hmin=0.15e-3, hmax=2.5e-3), Scenario(charging=True))
worst = Scenario(charging=True, thermal_over={BRAIN: {"perf": 412}, SCALP: {"perf": 53}, IMPLANT: {"k": 0.5}},
                 scar=0.002, scar_factor=0.0)
Lw = Link(eta_conv=0.40, Q2=15.0)
rec("stacked worst case (gap 0.15 mm)", build(HeadGeom(protrusion=0.002), hmin=0.15e-3, hmax=2.5e-3), worst, Lw)
rec("stacked worst case + P_load 150 mW", build(HeadGeom(protrusion=0.002), hmin=0.15e-3, hmax=2.5e-3), worst, Link(eta_conv=0.40, Q2=15.0, P_load=0.150))
R["sensitivity_extra"] = extra
json.dump(R, open("results_v2.json", "w"), indent=1)
