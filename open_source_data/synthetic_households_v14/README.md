# Indonesia synthetic household data

This folder contains the saved synthetic household data from the v14 Indonesia rooftop-PV, battery and HEMS study, together with the household figure-export tables saved on 30 November 2026. Data files retain the original numerical values. No household optimisation was rerun for this upload.

The main sample contains **900 synthetic households: 100 at each of 900, 1,300, 2,200, 3,500, 4,400, 5,500, 6,600, 7,700 and 10,600 VA**. Across the 47 saved run folders, there are 1,800 distinct `(va, idx)` pairs, including the independent second sample. Reusing an ID in several scenarios represents a paired model draw.

| Path | Contents |
| --- | --- |
| `results/synthetic_households.csv` | All 900 main-sample households, seeds, appliance-ownership indicators, consumption and daytime shares |
| `results/mc_base/rows.csv.gz` | 5,400 main-sample household-configuration outcomes: six configurations for every household |
| `results/mc_base/profiles.npz` | 10,800 main-sample seasonal import profiles: 900 households × six configurations × two seasons |
| `results/**/rows.csv.gz`, `profiles.npz`, `opts.json` | All archived household runs, sensitivity cases, payment cases, independent draws and diagnostic patches; options where supplied by the source |
| `results/household_ledger.csv`, `mc_base_household_case.csv` | Household outcomes, financial accounts and derived indicators |
| Remaining `results/` files | Class summaries, policy and budget scenarios, archived result tables and two cost-first dispatch result files in the original pickle format |
| `figure_exports_2026-11-30/` | 1,800 scenario-household PV outcomes: the same 900 households under market and cheaper-install prices, with summary and provenance |
| `data_public/` | Original aggregate residual-shape input and labelled synthetic PV substitute |
| `run_inventory.csv` | Household counts, case counts, solve statuses, duplicate keys and options for each of the 47 saved runs |
| `data_dictionary.csv` | Core household fields, configuration codes and commonly used outcome fields |
| `archive_file_checksums.csv` | Source archive paths, byte counts and SHA-256 hashes for files copied unchanged |
| `metadata.json` | Dataset scope, archive hashes, profile format and validation results |

## Read the data

CSV files use UTF-8. Pandas reads the compressed tables directly:

```python
from pathlib import Path
import numpy as np
import pandas as pd

root = Path("open_source_data/synthetic_households_v14")
households = pd.read_csv(root / "results/synthetic_households.csv")
outcomes = pd.read_csv(root / "results/mc_base/rows.csv.gz")

with np.load(root / "results/mc_base/profiles.npz", allow_pickle=False) as profiles:
    dry_load_kw = profiles["900|0|C0|dry"]
    wet_load_kw = profiles["900|0|C0|wet"]
```

Every NPZ key has the form `va|idx|case|season`. Every array contains 96 average-power values in **kW**, at 15-minute slots from 00:00 to 23:45 in the model's daily clock. Integrate with `sum(profile) * 0.25` for kWh per representative seasonal day. The arrays are representative-day-weighted seasonal means. **Full-year chronological household time series are not present in the source public archive or in this upload.**

`C0` is grid only, `C1` HEMS only, `C2` PV only, `C3` PV + HEMS, `C4` PV + BESS, and `C5` PV + BESS + HEMS. `C0` profiles represent baseline household demand; other cases represent grid imports after the corresponding technology and control. Wet months are January–March and November–December; remaining months are dry.

## Interpretation and archived diagnostics

The households are stochastic model draws using appliance-ownership priors, occupancy assumptions, calibrated residual shapes and daily activity. They are not observed household meter traces, verified PLN customers or mapped connections to the BRIN transformers or the OSM neighbourhood elsewhere in this repository. Independent draws use indices 100–199; the main sample uses 0–99. The seed is `100000 * (rating_index + 1) + idx`, using the nine ratings in ascending order.

Financial amounts are in IDR unless a column explicitly states a scale such as `_m` or `_t`; capacities are kWp for PV, kW for inverter and battery power, and kWh for battery energy. `annual_kwh` describes generated baseline annual consumption. The separate `load` and `imp` result columns are representative-day-weighted annual estimates for each configuration and can differ from `annual_kwh`.

All archived solve statuses are retained. The main `mc_base` run has all 5,400 cases marked `Optimal`. Some sensitivity, paid-control and diagnostic patch rows are marked `Infeasible`; use the recorded status when selecting usable outcomes. `matrix/patch_paid_base/rows.csv.gz` contains two records per household-case key, as in the original archive. Patches are diagnostic records rather than additional households. See `run_inventory.csv` before pooling runs; do not aggregate archived revisions or patches as independent observations.

The shipped study results used the original partner-derived PV input. `data_public/pv_library_substitute.npy` is a synthetic substitute, so rerunning the model with it gives different results. Its presence does not change the stored outputs. Full-year profiles, partner PV traces, metering exports and demonstration schedules are outside this dataset.

## Provenance and checks

Sources: `Indonesia_rooftop_PV_code_v14(2).zip` and `Indonesia-study(1).zip`. `SOURCE_README.md` and `SOURCE_CHANGELOG.md` reproduce the original code package's guide and history for context; scripts referenced there belong to that source package. This folder contains its data and public inputs.

All 226 saved results data files and three public input files were copied byte-for-byte, together with the two later figure-export CSVs. Transient `progress.txt` logs were omitted. The figure-provenance JSON retains its scientific definitions and input hashes; a private file identifier was removed.

Validation checked the main sample's IDs, rating counts and seed formula; all six main-sample configurations; every saved run's profile keys against its outcome rows; and every NPZ array's numeric type, finite values and length of 96. There are 58,493 saved household-case rows and 116,974 seasonal profiles across all run folders. The repository-level `FILE_MANIFEST.csv` covers this folder; run `python verify_manifest.py` from the repository root to verify file sizes and hashes.
