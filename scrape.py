#!/usr/bin/env python3
"""Snapshot a sample of current English river-level readings."""

import json
from pathlib import Path
import sys
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


BASE_URL = "https://environment.data.gov.uk/flood-monitoring/id/measures"
SOURCE = BASE_URL + "?" + urlencode({"parameter": "level", "_limit": 100})
OUTPUT = Path(__file__).parent / "data" / "latest.json"


def fetch_json(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "england-river-levels/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read(15 * 1024 * 1024 + 1)
    except (URLError, TimeoutError) as exc:
        raise RuntimeError(f"could not fetch Environment Agency API: {exc}") from exc
    if len(data) > 15 * 1024 * 1024:
        raise ValueError("response exceeds 15 MiB")
    return json.loads(data)


def normalize(payload):
    items = payload.get("items")
    if not isinstance(items, list):
        raise ValueError("Environment Agency response has no items list")
    readings = []
    for item in items:
        latest = item.get("latestReading") or {}
        readings.append(
            {
                "id": item.get("@id"),
                "label": item.get("label"),
                "station_reference": item.get("stationReference"),
                "unit": item.get("unitName"),
                "value": latest.get("value"),
                "date_time": latest.get("dateTime"),
            }
        )
    readings.sort(key=lambda reading: reading["id"] or "")
    return {"source": SOURCE, "sample_size": len(readings), "readings": readings}


def main():
    try:
        snapshot = normalize(fetch_json(SOURCE))
        OUTPUT.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"england-river-levels: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(snapshot['readings'])} river readings to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
