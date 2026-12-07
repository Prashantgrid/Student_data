# European portfolio ERA5 weather data

For the heat-related energy asset accumulation-risk study. Nine requested locations, with coordinates in `sites.csv`; hourly UTC data from 1991-01-01 through 2026-11-30 inclusive. Each site should have 314,832 hourly records (excluding header); the downloader computes the expected count independently. These are representative coordinates, not verified asset locations.

## Download and commit

From the repository root, using Python 3.9+:

```sh
python open_source_data/era5_europe/download_era5.py
git add open_source_data/era5_europe/*.csv open_source_data/era5_europe/*.metadata.json
git commit -m "Add nine ERA5 hourly weather datasets"
git push origin main
```

The downloader uses yearly requests to the Open-Meteo archive API (explicit ERA5 model), checks timestamps, units, missing values and record counts, and writes one combined CSV and one provenance JSON per site. API access from the assistant's execution environment failed; the data files have not yet been downloaded or validated. If recent ERA5 observations are unavailable, the downloader stops rather than fabricating data. The API may impose usage limits; use only in accordance with its terms.

Columns: time (UTC), 2 m air temperature (°C), 100 m wind speed (m/s), shortwave radiation (W/m², preceding-hour mean). Radiation is not sunshine duration. Temperature is at 2 m rather than hub height. Gridded reanalysis is not on-site measured weather.

Source: Copernicus Climate Change Service (C3S), ECMWF ERA5 reanalysis, accessed via [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api). Credit Open-Meteo and Copernicus/ECMWF when publishing derived data; see [Open-Meteo terms and licensing](https://open-meteo.com/en/terms). Free API is intended for non-commercial use.
