"""Run the whole pipeline of the article, in order, and log what happened.

    python3 reproduce_all.py           full pipeline
    python3 reproduce_all.py --quick   benchmarks and the Kim et al. reproduction only
"""
import subprocess, sys, time

FULL = ['bench_axi.py', 'bench_line.py', 'bench_boundary.py', 'bench_aniso.py', 'kim2007_repro.py', 'run_studies.py', 'run_extra.py', 'run_pmax.py', 'check3d_independent.py', 'compare_competing.py', 'make_figures.py']
QUICK = ["bench_axi.py", "bench_line.py", "bench_boundary.py", "bench_aniso.py", "kim2007_repro.py"]
steps = QUICK if "--quick" in sys.argv else FULL
log = open("reproduce_all.log", "w")
ok = True
for s in steps:
    t = time.time()
    r = subprocess.run([sys.executable, s], capture_output=True, text=True)
    msg = f"{s:28s} {'OK ' if r.returncode == 0 else 'FAIL'} {time.time() - t:7.1f} s"
    print(msg, flush=True); log.write(msg + "\n" + r.stdout[-4000:] + r.stderr[-4000:] + "\n")
    if r.returncode != 0:
        ok = False; print(r.stderr[-2000:]); break
log.close()
sys.exit(0 if ok else 1)
