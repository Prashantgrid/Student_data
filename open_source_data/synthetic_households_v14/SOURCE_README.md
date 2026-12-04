# Who gains, who pays: rooftop solar without export credits in Indonesia (code and results)

Code, public inputs and results behind the paper *Who gains, who pays: Rooftop solar and pathways to a just energy
transition in Indonesia after net metering*. The revision history is in `CHANGELOG.md`.

## Environment

Python 3.13 (the interpreter is not a package). Install the pinned packages with

```bash
python3 -m pip install -r requirements.txt
```

Solver: HiGHS 1.16 through `highspy`, PuLP 2.9, one thread, relative MIP gap 0.5 %, 240 s per solve.
Household seed = 100000 x (rating index + 1) + draw; PV library seed 2026; every configuration of a household sees
the same demand and weather. Folders are found relative to the package; set `STUDY_ROOT` to move them.

```bash
python3 -m pytest -q tests      # 17 tests; run with the partner PV library or the public substitute
```

## What is included

| Path | Content |
|---|---|
| `src/`, `tests/` | model, analysis, tables, figures, checks |
| `data_public/residual_shapes.json` | residual load shapes (R-1 feeder profile; R-2/R-3 average of four partner homes) |
| `data_public/pv_library_substitute.npy` | synthetic substitute for the PV library (same format, daylight window and daily yield statistics) |
| `results/<run>/rows.csv.gz` | every solved household-configuration: sizes, bills, costs, energy flows |
| `results/<run>/profiles.npz` | seasonal mean-day import profile of every household-configuration (96 values) |
| `results/<run>/opts.json` | the run's options (used to compute technology costs from sizes) |
| `results/**/*.csv` | all result tables (scenarios, pathways and draws, household indicators, review checks) |

Not included, because the partner data are not redistributable: the partner metering export, the PV library built
from it (`data_private/pv_library.npy`), the name-to-pseudonym map, full-year household profiles and the measured-home
schedules (`data_private/measured_demo.pkl`). Households are identified by anonymised codes only.

## What can be rerun

```bash
cd src && ./run_all.sh analysis   # steps 2-3: accounts, tables, figures, checks, from the shipped household results
cd src && ./run_all.sh            # steps 1-3: also re-solves every household (about 30 h on two cores)
```

* **Steps 2 and 3** (national accounts, recovery rules, incidence, uncertainty draws, tables, all figures except the
  measured home) run from the packed household results without solving any household. They end with
  `check_package.py`, which asserts that the result files exist, that the main runs are complete and optimal, that the
  stakeholder accounts close in every scenario, that technology costs equal the direct calculation from sizes, that the
  fixed-budget analysis reproduces the scenarios at zero budget and never overspends, and that headline numbers match
  the text. Tables are written to the manuscript folder `paper_v14/` (set `STUDY_PAPER` to change it).
* **Step 1** solves the households. With the public PV substitute it runs end to end, but its PV shapes differ from the
  partner library, so its results differ from the paper's. With the partner library (available subject to the
  partner's consent; place it at `data_private/pv_library.npy`) it reproduces them.

## Main scripts

1. **Household runs** (`run_mc.py`): economic control, all six configurations; paid-peak control; cheaper installs;
   installation-cost decomposition; timers and manual shifting; payment ladder; review checks (battery rules,
   coverage, joint demand, bill-charge feedback, second sample); sensitivity runs; cost-first re-dispatch
   (`gf_standard.py`, `gf_standard_matrix.py`).
2. **National accounts**: `pathways_v2.py`, `matrix.py` (four pathways x three control logics), `grid_stress.py`;
   fixed-budget household support: `rev14_budget.py` (four allocation rules, budgets of IDR 0.5-50 trillion).
3. **Tables, figures, checks**: `rev10_*`, `rev12_*`, `rev13_*`, `rev14_outputs.py`, `gen_matrix_tables_v11.py`, `rev11_checks.py`,
   `figs_v10.py`, `paper_numbers_v10.py` (prints each quoted number next to its source) and `check_package.py`.

`pack_runs.py` writes the packed public form of the household runs.
