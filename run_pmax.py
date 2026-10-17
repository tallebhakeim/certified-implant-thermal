"""Certified admissible received power: largest P_load whose certified UPPER bound stays below a limit,
by bisection on direct certified evaluations (no linearisation)."""
import json
from implant_v2_core import *
hm = build(hmin=0.15e-3, hmax=2.5e-3); hmw = build(HeadGeom(protrusion=0.002), hmin=0.15e-3, hmax=2.5e-3)
worst = dict(thermal_over={BRAIN: {"perf": 412}, SCALP: {"perf": 53}, IMPLANT: {"k": 0.5}}, scar=0.002, scar_factor=0.0)
res = {}
for label, H, skw, lkw in [("baseline", hm, {}, {}), ("stacked worst case", hmw, worst, dict(eta_conv=0.40, Q2=15.0))]:
    ed = eddy_fields(H, Link(**lkw))
    for qoi, lim in [("cortex", 1.0), ("cortex", 2.0), ("surface", 2.0)]:
        lo, hi = 0.0, 1.0
        for it in range(14):
            mid = 0.5 * (lo + hi)
            o = run_case(H, Scenario(charging=True, **skw), Link(P_load=mid, **lkw), eddy=ed)
            up = o[qoi + "_peak"][1]
            lo, hi = (mid, hi) if up <= lim else (lo, mid)
        res[f"{label} | {qoi} <= {lim} K"] = lo
        print(f"{label:20s} {qoi:8s} <= {lim} K : P_load max = {lo*1e3:.1f} mW", flush=True)
json.dump(res, open("pmax_results.json", "w"), indent=1)
