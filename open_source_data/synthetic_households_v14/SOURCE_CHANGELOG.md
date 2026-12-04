# Revision history

Kept for transparency; the run guide in README.md is self-contained.

### Revision of 24 November 2026

Frozen base outputs in `results/` were not rewritten. Revision runs and tables are in `results/revision/`.

- New optional model inputs (defaults reproduce the base case; two base households re-solved identically):
  `pv_min`, `pv_fix_idr` (package size and fixed cost), `evpeak_price` with `evpeak_from`/`evpeak_to`
  (payment per kW-yr of the mean daily import peak in a window), and the load-generator multipliers
  `cons_mult` and `day_tilt` (consumption level, daytime share of the residual load).
- `src/revision_params.py` corrects the 900 VA non-subsidised customer count to 29.0 M for national scaling.

```bash
cd src
./run_revision.sh          # 0.5 kWp minimum, 0.5 kWp kit at IDR 2 M fixed cost, daytime share +/-30 %, consumption +/-20 %
./run_revision_gfp.sh      # peak-based grid-friendly HEMS, 17:00-24:00 window, 1x and 10x network value
./run_revision_gfd.sh      # daily-peak grid-friendly HEMS, 10x network value
python3 revision_tables.py && python3 revision_national.py && python3 revision_sens.py && python3 grid_stress.py
python3 supp_gf_table.py && python3 figs_ieee.py && python3 paper_numbers_rev.py
```

### Review 4 (manuscript v10)

Frozen base outputs and the earlier revision outputs are unchanged; the previous versions of the files that the
account reruns rewrite are archived in `results/archive_v9/`. New runs and tables are in `results/rev7/`.

- `src/revision_params.py`: R-2 and R-3 customer counts follow the official group totals of PLN Statistics 2024
  (2.249 and 0.429 million); the split among ratings is an assumption stated in the code and in Supplementary Table S4.
- `src/model.py`: new option `hems_standby_scale` (default 1.0) for timers and manual shifting.
- `src/run_rev7.sh`: installation-cost decomposition (`fix2_min1`, `fix6_min05`), manual shifting and timers
  (`manual`, `timer`), and the payment ladder at 1, 2.5 and 5 times the network value (`ladder_x*`; 1x on 30 and 2.5x and 5x on
  20 households per rating via `run_rev7b.sh`; the ladder is evaluated on the first 20 per rating; rates 0 and 10 come
  from `mc_base` and `matrix/paid_base`).

```bash
cd src
./run_rev7.sh                                   # new household runs (about 2 h on two cores)
python3 pathways_v2.py 100 200 && python3 matrix.py && python3 grid_stress.py   # accounts with the new weights
python3 rev10_household.py                      # household indicators, NPV distributions, break-even costs
python3 rev10_runs.py                           # decomposition, shifting alternatives, payment ladder
python3 rev10_tables.py                         # LaTeX tables of paper_v10 (and supp_extra for the supplement)
python3 gen_matrix_tables_v10.py                # Supplementary Table S10
python3 figs_v10.py                             # Figs. 2-8 (Fig. 1 is TikZ: paper_v10/fig_framework_v10.tex)
python3 paper_numbers_v10.py                    # checks every number quoted in the text
```

### Review 5 (manuscript v11)

- `model.py`: options `bat_surplus_only` (no charging while the home imports) and `bat_excl` (no simultaneous
  charging and discharging), both binary; defaults off, so earlier runs are unchanged.
- `pathways_v2.py`: PLN's shortfall now holds financial flows only; the network value is reported separately
  (`pln_incl_network_t_yr`) and no longer reduces the levy. Social value by avoided-cost basis, carbon and surplus
  (`soc_<SR|LR>_<0|C>_<B|A>_t`). Recovery rules renamed: separate levy; higher state compensation.
- `run_rev8.sh` and `rev11_checks.py`: strict battery rules, cheaper-installs coverage, joint demand sensitivity.
- `rev10_runs.py boot`: paired bootstrap of the payment ladder.
- Earlier outputs that these reruns rewrite are archived in `results/archive_v10/`.

### Review 6 (manuscript v12)

- `model.py`: option `levy_idr` (default 0) adds a recovery levy, before taxes, to the import price.
- `run_rev9.sh`: all 900 households re-optimised (grid only, PV, PV + HEMS) with the iterated levy, for the market
  baseline (`results/rev9/levy_M`) and cheaper installs (`levy_C`).
- `rev12_levy.py`: levy feedback; fixed-design iteration to a fixed point, then the re-optimised runs
  (`results/rev9/levy_feedback.csv`).
- `rev12_batrules.py`: strict battery rules under paid-peak control with national weights, choices, payments, paid and
  aggregate peak reduction and the payment-to-value ratio (`results/rev9/battery_rules_national.csv`).
- `figs_v10.py`: the levy reference case in Fig. 4 is labelled "market baseline", not "today".
- `rev11_checks.py`: Supplementary Section S17 gains Tables S21 (national battery rules) and S22 (levy feedback).
- Manuscript sources in `paper_v12/`; `paper_v11/` is kept unchanged.

### Review 7 (manuscript v13)

- Social accounts: technology costs are computed directly from sizes and cost parameters (`metrics.resource_cost`;
  `analyze_policy.household_ledger(df, opts)`). The paid-peak penalty term no longer enters resource costs. The ledger
  keeps the bill, the payment and the objective separately (`hh_value`, `penalty_pv`, `objective_slack`).
  `matrix.py` asserts that the stakeholder accounts close in every scenario. Paid-peak social values change; economic
  results do not.
- Cost-first ledger: every flow of a re-dispatched household moves with its schedule (`gf_standard*.py` store annual
  flows; outputs `*_v13.pkl`).
- `metrics.cashflows`: the battery replacement excludes the scaled fixed cost, as in the optimiser.
- `rev13_breakeven.py`: component break-even prices at fixed designs, checked against re-optimised runs.
- `rev13_allowance.py`: recalculated compensation allowance through the levy and bill credits.
- `rev13_evidence.py`: consumption against PLN statistics; load-generator adjustments (now recorded by `loadgen`).
- `run_rev10.sh`, `rev13_convergence.py`: independent second sample (draws 100-199, `MC_START`), convergence.
- `rev13_roof.py`: correlated roof eligibility. `rev13_costcheck.py`: ledger against direct technology costs.
- Near-break-even household re-solved at a 0.01% gap (`results/rev10/near_margin_resolve.csv`).
- Package: `paths.py` (`STUDY_ROOT`), no fixed machine paths; pinned `requirements.txt`; missing residual shapes
  raise an error; public PV substitute (`make_pv_substitute.py`); `pack_runs.py` and `analyze.load_packed` for the
  public household results; `opts.json` per run; `run_all.sh analysis`; `check_package.py` assertions.
- Figures: measured-home legend and sizes corrected; payment ladder moved to the supplement.
- Manuscript sources in `paper_v13/`; `paper_v12/` is kept unchanged.
- `config_tables.py` writes the configuration tables to the current manuscript (it was the only table source outside
  the entry point). `analyze.n_households` counts households in per-household or packed folders. `rev12_levy.py` reads
  the levy from `opts.json`. A failed solve can no longer be chosen (`load_runs` blanks its cost).
- Clean-directory test: tests pass with the public PV substitute; `run_all.sh analysis` reproduces every result
  table and LaTeX table; a step-1 run solves end to end.
- Style pass (`src/style_v13b.py`): plain, positive sentences; no 'asks'; no 'X, not Y' caveats; 'four times as many' instead of 'quadruple'.

### Review 8 (manuscript v14): fixed-budget household support

No household was re-solved; the frozen runs and earlier tables are unchanged (identical numbers in every regenerated
table, checked by diff against `paper_v13/`).

- New question: with a fixed support budget, which households should receive support, and how much?
  `rev14_budget.py` computes each synthetic household's shortfall (present cost of its best PV option minus its best
  option without PV) from the solved runs and allocates one-off budgets of IDR 0.5-50 trillion under four rules: equal
  grant (amount chosen per budget from 0.25-40 M IDR, lottery when oversubscribed), equal grant for 900-2,200 VA,
  grant sized to each shortfall (smallest first), and the same for 900-2,200 VA. Hurdle IDR 100,000 (10 % of upfront
  cost as a check); grants capped at upfront cost; market prices and cheaper installs. A fixed grant leaves marginal
  incentives unchanged, so designs stay optimal. Outputs: `results/rev11/budget_runs.csv`.
- `rev14_outputs.py`: main-text table at IDR 5 trillion (`tab_budget.tex`; participation, household gains, PLN
  shortfall, cost to a 900 VA household without PV), supplementary Section S19 (`supp_rev14.tex`; budget grid, hurdle,
  fiscal view, recalculated allowance, social value, untargeted grants as upper bound) and
  `results/rev11/budget_summary.csv`.
- Figures: new Fig. 5 (`fig5_budget`): households added against the budget for the four rules. Fig. 4 drops untargeted
  grants and adds targeted grants, cheaper installs + targeted grants, and the combined package with bill credits.
- Wording: 'levy' becomes 'additional charge on electricity bills' (short: 'bill charge') in the manuscript, the
  supplement, the table generators and Fig. 3b. File and variable names keep `levy`.
- `paths.PAPER` names the current manuscript folder; all table generators write there (`paper_v14/`).
- `check_package.py`: a zero budget reproduces the market and cheaper-installs scenarios; no rule spends more than its
  budget; the accounts close in every budget run; added households never fall as the budget grows; budget headline
  numbers.
- `run_all.sh analysis` runs `rev14_budget.py` and `rev14_outputs.py` before the figures.
- Manuscript: four research questions; Section 2 opens with the electricity context (2024 generation mix, RUPTL
  2025-2034, 100 GWp programme; sources verified on the web, November 2026); new Sections 3.5 and 4.3; funding-route
  paragraph; policy table row; abstract and highlights rewritten. Sources in `paper_v14/`; `paper_v13/` is kept unchanged.
