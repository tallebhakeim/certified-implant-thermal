# Certified thermal bounds for an inductively charged cortical implant

Code and data for

> Guaranteed goal-oriented bounds on the local temperature rise of an inductively charged cortical implant. H. Talleb.

Every number, table and figure of the article is produced by the scripts here. Nothing is transcribed
by hand.

## Reproduce everything

```
pip install -r requirements.txt
python3 reproduce_all.py           # full pipeline, about 15 to 25 minutes on a laptop
python3 reproduce_all.py --quick   # benchmarks and the Kim et al. reproduction only, about 2 minutes
```

The run writes `reproduce_all.log` and regenerates the JSON results and `figures/`. The JSON files
committed here are the results quoted in the article, so a fresh run can be compared with them.

## What is where

| Path | Contents | Article |
|---|---|---|
| `certex/` | frozen subset of the certified solvers: axisymmetric Pennes with guaranteed goal-oriented bounds (`pennes_axi_cert.py`), axisymmetric eddy currents (`eddy_axi.py`), head and implant geometry, mesh and tissue properties (`implant_axi.py`) | Section 2 |
| `dgm/` | P1 assembly in 3D, used by the independent 3D solver only | Section 3.2 |
| `implant_v2_core.py` | the coupled model: inductive link, power budget, certified thermal brackets | Section 2 |
| `bench_*.py` | closed-form layered benchmarks (cell, interface, outer-surface means, orthotropic layer) | Section 3.1, Figure 2a |
| `check3d_independent.py` | independent 3D tetrahedral solver | Section 3.2 |
| `compare_competing.py` | plain P1 values, grid convergence index and certified brackets on five meshes | Section 3.3, Table 4 |
| `kim2007_repro.py`, `kim_fig8_digitised.json` | reproduction of the published measurements of Kim et al. (2007) | Section 3.4, Figure 3 |
| `run_studies.py`, `run_extra.py`, `run_pmax.py` | convergence, sensitivity, cell size, transient, worst case, certified admissible power | Sections 4 and 5 |
| `make_figures.py` | all figures | Figures 1 to 7 |
| `litsearch/` | log of the systematic literature search for published heating measurements | Section 3.4 |

## Data from other work

No experiment was performed for this study. `kim_fig8_digitised.json` holds the measured points of
Figure 8 of S. Kim, P. Tathireddy, R. A. Normann and F. Solzbacher, "Thermal impact of an active 3-D
microelectrode array implanted in the brain", IEEE Trans. Neural Syst. Rehabil. Eng. 15(4):493-501,
2007, doi:10.1109/TNSRE.2007.908429, digitised from the published figure (numerical values only; the
figure itself is not reproduced). Tissue properties are the IT'IS Foundation database V4.1 mean values.

## Literature-search log

`litsearch/` documents the systematic search (PubMed, Europe PMC, OpenAlex, Semantic Scholar,
Crossref, FDA summaries, forward citation chaining) behind the statement of Section 3.4 that no
temperature measurement has been published for a centimetre-scale cranial unit with known power.
`SYNTHESE.md` is the summary; the four other files are the per-angle logs with their queries. The
working notes are in French. No full text of any article is redistributed.

## Citation

Archived on Zenodo: https://doi.org/10.5281/zenodo.25282146 (all versions),
https://doi.org/10.5281/zenodo.25282147 (version 1.0.0). See `CITATION.cff`.

## Licence

MIT, see `LICENSE`.

## On tool use

A generative artificial-intelligence assistant was used while developing this code and drafting the
article, as declared in the manuscript. No figure, number or table is produced by that assistant: each
is the output of the deterministic scripts in this repository.
