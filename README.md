# Indonesia household energy study data

| Folder | Contents |
| --- | --- |
| [partner_data](partner_data/) | Household measurement exports, appliance inventory, reconstructed demand and coverage audits; household labels replaced by anonymous IDs |
| [open_source_data](open_source_data/) | Original public Indonesian household and transformer measurements, 15-minute household conversions, reference weather, the synthetic household dataset and a labelled synthetic PV substitute |
| [survey_data](survey_data/) | CLASP/Ipsos aggregate survey inputs, appliance ownership priors and derived usage templates used by the study |

Each folder documents provenance, units and limitations. These are data inputs, processed datasets and saved synthetic study outcomes. No optimisation was rerun for these uploads. Earlier study inputs and v14 parameterisations retain separate version folders.

The [synthetic household dataset](open_source_data/synthetic_households_v14/) includes all 900 main-sample households, all 47 saved run folders, independent draws, seasonal 15-minute import profiles and household financial outcomes. The saved profiles are seasonal mean days; full-year chronological household traces are absent from the source public archive.

Large partner CSV files use lossless `.csv.gz` compression. Read with `pandas.read_csv(path)` or decompress with `gzip -dk file.csv.gz`.

`FILE_MANIFEST.csv` gives file sizes and SHA-256 hashes. Run `python verify_manifest.py` to verify a checkout.
