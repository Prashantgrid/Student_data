"""Rebuild the neighbourhood extract and geographical preview from saved OSM data."""
from collections import Counter
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BOUNDS = (-6.383809, 106.841193, -6.380191, 106.844807)  # S, W, N, E


def build():
    raw = json.loads((ROOT / "overpass_response.json").read_text())
    assert not raw.get("remark"), raw.get("remark")
    nodes = {e["id"]: e for e in raw["elements"] if e["type"] == "node"}
    features = []
    for element in raw["elements"]:
        tags = element.get("tags", {})
        if element["type"] == "way" and any(k in tags for k in ("building", "highway", "power")):
            coords = [[nodes[n]["lon"], nodes[n]["lat"]] for n in element["nodes"]]
            assert len(coords) >= 2
            closed = element["nodes"][0] == element["nodes"][-1]
            polygon = closed and ("building" in tags or tags.get("area") == "yes")
            if polygon:
                assert len(coords) >= 4 and coords[0] == coords[-1]
            geometry = {"type": "Polygon" if polygon else "LineString", "coordinates": [coords] if polygon else coords}
        elif element["type"] == "node" and "power" in tags:
            geometry = {"type": "Point", "coordinates": [element["lon"], element["lat"]]}
        else:
            continue
        key = f'{element["type"]}/{element["id"]}'
        features.append({"type": "Feature", "id": key, "properties": {"@id": key, **tags}, "geometry": geometry})
    assert len({f["id"] for f in features}) == len(features)
    geo = {"type": "FeatureCollection", "generator": "Saved Overpass response converted to GeoJSON; original OSM IDs and tags retained", "copyright": "© OpenStreetMap contributors", "license": "https://opendatacommons.org/licenses/odbl/1-0/", "timestamp": raw["osm3s"]["timestamp_osm_base"], "features": features}
    (ROOT / "neighbourhood.geojson").write_text(json.dumps(geo, ensure_ascii=False, indent=2) + "\n")
    south, west, north, east = BOUNDS
    lat = math.radians((south + north) / 2)
    metres_lat = 111132.92 - 559.82 * math.cos(2 * lat) + 1.175 * math.cos(4 * lat) - 0.0023 * math.cos(6 * lat)
    metres_lon = 111412.84 * math.cos(lat) - 93.5 * math.cos(3 * lat) + 0.118 * math.cos(5 * lat)
    width, height = (east - west) * metres_lon, (north - south) * metres_lat
    counts = {key: sum(key in f["properties"] for f in features) for key in ("building", "highway", "power")}
    meta = {"area_name": "Pesona Khayangan / Jalan Sentosa Raya area, Depok, West Java, Indonesia", "retrieved_on": "2026-12-03", "osm_database_timestamp": raw["osm3s"]["timestamp_osm_base"], "bbox_south_west_north_east": list(BOUNDS), "centre_latitude_longitude": [-6.382, 106.843], "approximate_width_height_metres": [round(width, 2), round(height, 2)], "coordinate_reference_system": "WGS 84 longitude/latitude (GeoJSON RFC 7946)", "feature_count": len(features), "counts_by_tag": counts, "geometry_counts": dict(Counter(f["geometry"]["type"] for f in features)), "attribution": "© OpenStreetMap contributors", "licence": "ODbL-1.0", "licence_url": "https://opendatacommons.org/licenses/odbl/1-0/", "relationship_to_brin_transformers": "Unknown; geographical example only", "electrical_topology_verified": False, "geometry_clipped_to_bbox": False}
    meta["files"] = [{"path": name, "bytes": (ROOT / name).stat().st_size, "sha256": hashlib.sha256((ROOT / name).read_bytes()).hexdigest()} for name in ("neighbourhood.geojson", "overpass_response.json")]
    (ROOT / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon, Patch
    from matplotlib.lines import Line2D
    fig, ax = plt.subplots(figsize=(7, 7.7))
    ax.set_facecolor("#f6f7f7")
    for f in features:
        g, p = f["geometry"], f["properties"]
        if g["type"] == "Polygon":
            xy = [((x - west) * metres_lon, (y - south) * metres_lat) for x, y in g["coordinates"][0]]
            ax.add_patch(Polygon(xy, facecolor="#b6c6d0", edgecolor="#8195a3", linewidth=0.25, zorder=1))
        elif g["type"] == "LineString":
            xy = [((x - west) * metres_lon, (y - south) * metres_lat) for x, y in g["coordinates"]]
            ax.plot(*zip(*xy), color="#435464", linewidth=1.5 if p.get("highway") in ("secondary", "tertiary") else 0.8, zorder=2)
    ax.set(xlim=(0, width), ylim=(0, height), aspect="equal", xlabel="East from query boundary (m)", ylabel="North from query boundary (m)")
    ax.set_title("Pesona Khayangan area, Depok\nMapped buildings and roads · approximately 400 × 400 m", loc="left", fontsize=12, pad=13)
    ax.legend(handles=[Patch(facecolor="#b6c6d0", label="Mapped buildings"), Line2D([0], [0], color="#435464", label="Mapped roads / paths")], loc="upper left", fontsize=8, framealpha=0.95)
    ax.annotate("N", xy=(width - 20, height - 23), xytext=(width - 20, height - 58), ha="center", fontsize=10, arrowprops={"arrowstyle": "->", "color": "#253545"})
    ax.plot([20, 120], [20, 20], color="#253545", linewidth=3)
    ax.text(70, 27, "100 m", ha="center", fontsize=8)
    fig.text(0.13, 0.075, "Real geography; electrical connectivity and transformer placement are unverified.", fontsize=8)
    fig.text(0.13, 0.047, "© OpenStreetMap contributors · Data: ODbL 1.0 · www.openstreetmap.org/copyright", fontsize=7.5)
    fig.subplots_adjust(left=0.13, right=0.97, top=0.9, bottom=0.15)
    fig.savefig(ROOT / "preview.png", dpi=180)
    plt.close(fig)
    print(json.dumps({"features": len(features), "counts": counts, "width_height_metres": [width, height]}))


if __name__ == "__main__":
    build()
