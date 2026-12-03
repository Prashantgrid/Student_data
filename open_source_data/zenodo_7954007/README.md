# BRIN Jabodetabek transformer measurements

Original public measurement workbooks downloaded from [Zenodo record 7954007](https://zenodo.org/records/7954007) on 2026-12-03 for the Indonesia household PV/BESS/HEMS study. The four `.xlsx` files are preserved byte for byte with their original filenames.

## Source and attribution

Abdul Wachid Syamroni and Abduh Aziz Basharah (Indonesia National Research and Innovation Agency, BRIN). *Time Series Measurement Data of Medium Voltage | Low Voltage [MV|LV] Feeders in Jabodetabek Regions Indonesia – District Incoming Transformers of 630 kVA & 400 kVA (20 kV | 0.4 kV)*. Version 1, Zenodo, publication date 2022-04-18. DOI: [10.5281/zenodo.7954007](https://doi.org/10.5281/zenodo.7954007).

Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Attribute the creators and DOI, link the licence, and identify any changes when reusing or publishing derived results. No changes were made to the original workbooks. Supporting inventory and checksum files were generated for this repository. A BibTeX citation is provided in `citation.bib`; the original record metadata is in `record_metadata.json`.

The source notes that measurements were collected as part of research engineering work at BPPT, the Agency for the Assessment and Application of Technology.

## Files

| Location | Transformer | Nominal sampling interval | Original workbook size (bytes) |
| --- | --- | --- | --- |
| 1 | 630 kVA, 20/0.4 kV | 1 minute | 6,787,150 |
| 2 | 400 kVA, 20/0.4 kV | 5 minutes | 225,901 |
| 3 | 400 kVA, 20/0.4 kV | 5 minutes | 227,809 |
| 4 | 400 kVA, 20/0.4 kV | 5 minutes | 1,121,825 |

Total original data: 8,362,685 bytes. Workbooks are in `raw/`. `download_checksums.json` records source download URLs, expected and observed sizes, source MD5 hashes, SHA-256 hashes, and Git blob identifiers. All four source MD5 hashes and sizes were verified; each XLSX ZIP container passed its integrity check. `workbook_inventory.json` records worksheet names, dimensions and introductory/header rows without altering the data. Its XML row counts are not counts of validated measurement samples.

## Scope and preparation for analysis

The source describes approximately seven days of three-phase measurements in 2016, including voltage, current, active/reactive/apparent power, power factor and, where available, harmonic and calculated quantities. Inspect each workbook's actual channels and units before use. For example, Locations 2 and 3 label active power in W, reactive power in var and apparent power in VA; these must be converted explicitly for kW/kvar/kVA analysis.

Locations 1 and 4 use instrument-export layouts with metadata preceding the data table; Locations 2 and 3 use shorter tabular layouts. Dates, time intervals, gaps, duplicated timestamps, sign conventions, measurement boundaries and any precomputed loss formulas require validation before combining them with PV profiles. The descriptive date label in Location 2 is internally inconsistent (it calls 3 June 2016 a Thursday); preserve the raw values and validate the numeric timestamps independently. The metadata does not establish a timezone or customer connection-rating mix for each transformer.

These are real transformer measurement time series. The record does not provide line-section connectivity, impedances, cable lengths, household connection locations or a complete PLN feeder model. Any added LV topology and allocation of synthetic households must therefore be documented as modelling assumptions. Losses calculated under assumed network parameters must be distinguished from supplied measured quantities and workbook-derived quantities.

The national household evening peak alone does not establish the peak or reinforcement requirement of an individual transformer or feeder. Use the local measured profile, apparent-power loading, voltage and reverse-flow constraints when assessing network effects. A short measurement window cannot establish annual network investment savings or national representativeness.

This addition makes the source data available. It does not contain a new PV-adoption simulation, a power-flow run or a manuscript revision.
