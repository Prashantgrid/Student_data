"""Download hourly ERA5 records; Python 3.9+, standard library only."""
import csv
import datetime as dt
import json
import math
import os
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parent
START = dt.date(1991, 1, 1)
END = dt.date(2026, 11, 30)
VARS = ["temperature_2m", "wind_speed_100m", "shortwave_radiation"]
UNITS = ["temperature_2m (°C)", "wind_speed_100m (m/s)", "shortwave_radiation (W/m²)"]
API = "https://archive-api.open-meteo.com/v1/archive"

def fetch(params):
    url = API + "?" + urlencode(params)
    for attempt in range(5):
        try:
            with urlopen(Request(url, headers={"User-Agent": "ERA5-academic-data-retrieval/1.0"}), timeout=120) as r:
                return json.load(r)
        except (HTTPError, URLError, TimeoutError) as e:
            if isinstance(e, HTTPError) and e.code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            time.sleep(60 * (attempt + 1))

def get_site(site):
    name = site["site"]
    output = ROOT / (name + ".csv")
    temp = output.with_suffix(".csv.part")
    meta = []
    count = 0
    with temp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", *UNITS])
        for year in range(START.year, END.year + 1):
            start = max(START, dt.date(year, 1, 1))
            end = min(END, dt.date(year, 12, 31))
            params = dict(latitude=site["latitude"], longitude=site["longitude"],
                          start_date=start.isoformat(), end_date=end.isoformat(),
                          hourly=",".join(VARS), models="era5",
                          wind_speed_unit="ms", timezone="GMT", format="json")
            data = fetch(params)
            hourly = data["hourly"]
            units = data["hourly_units"]
            expected = (end - start).days * 24 + 24
            if any(len(hourly[k]) != expected for k in ["time", *VARS]):
                raise ValueError(f"{name} {year}: wrong record count")
            if [units[k] for k in VARS] != ["°C", "m/s", "W/m²"]:
                raise ValueError(f"{name} {year}: unexpected units {units}")
            first = dt.datetime.combine(start, dt.time())
            for i, row in enumerate(zip(hourly["time"], *(hourly[k] for k in VARS))):
                timestamp, *values = row
                if dt.datetime.fromisoformat(timestamp) != first + dt.timedelta(hours=i):
                    raise ValueError(f"{name}: timestamp gap/duplicate at {timestamp}")
                if any(v is None or not isinstance(v, (int, float)) or not math.isfinite(v) for v in values):
                    raise ValueError(f"{name}: missing/nonfinite data at {timestamp}")
                writer.writerow(row)
                count += 1
            meta.append(dict(year=year, source_url=API+"?"+urlencode(params),
                             latitude=data.get("latitude"), longitude=data.get("longitude"),
                             elevation=data.get("elevation"), units=units))
            print(name, year, expected, flush=True)
            time.sleep(1)
    if count != ((END - START).days + 1) * 24:
        raise ValueError(f"{name}: incomplete total")
    os.replace(temp, output)
    (ROOT / (name + ".metadata.json")).write_text(json.dumps({
        "site": site, "model": "ERA5", "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "rows": count, "timezone": "UTC", "chunks": meta
    }, indent=2), encoding="utf-8")
    print(f"Saved {output}: {count} rows", flush=True)

if __name__ == "__main__":
    with (ROOT / "sites.csv").open(newline="", encoding="utf-8") as f:
        for site in csv.DictReader(f):
            get_site(site)
