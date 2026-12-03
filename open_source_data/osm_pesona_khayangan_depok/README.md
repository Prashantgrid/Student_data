# Pesona Khayangan, Depok

Residential neighbourhood around Pesona Khayangan and Jalan Sentosa Raya, Depok, West Java, in Jabodetabek, Indonesia; approximately 400 × 400 m centred at 6.382000° S, 106.843000° E.

`neighbourhood.geojson` contains **525 mapped building outlines and 70 mapped highway ways**. These are OSM objects, not a count of households or electrical line sections. The buildings include some commercial and community premises. **No objects tagged `power` were returned** by this query; that does not establish that electrical equipment is absent.

Source: OpenStreetMap, retrieved through Overpass Turbo on 2026-12-03. OSM database timestamp: 2026-12-03T19:32:57Z. Attribution: **© OpenStreetMap contributors**. The map data and GeoJSON extract are available under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/); see [OpenStreetMap copyright and licence](https://www.openstreetmap.org/copyright).

## Contents

- `neighbourhood.geojson`: WGS 84 longitude/latitude geometry, retaining OSM IDs and original tags.
- `overpass_response.json`: original query response copied from Overpass Turbo's Data panel.
- `query.overpassql`: executed query with a fixed, reproducible bounding box.
- `metadata.json`: bounds, dimensions, counts and checksums of the two data files.
- `preview.png`: map of the extracted buildings and roads within the query box.
- `prepare_extract.py`: validates and rebuilds the GeoJSON, metadata and preview; requires Python and matplotlib.

The GeoJSON was converted from the raw response after the browser's file-export control did not return a usable download. Every returned way is retained with its complete node geometry. Closed building ways become polygons; highway ways remain lines. No building or road coordinates were invented. The query follows the requested node/way filters and does not request relations. Ways selected by Overpass can extend outside the bounding box; the preview clips their display to the box, while the GeoJSON preserves them in full.

This is **real neighbourhood geography for an assumed electrical network**. It is not a verified PLN feeder, a known 400 kVA transformer service area, or the area supplied by any BRIN transformer. Household counts, transformer placement, electrical connectivity, conductor parameters and connections to buildings must be specified separately as modelling assumptions. Do not equate buildings with households or road connectivity with electrical connectivity.
