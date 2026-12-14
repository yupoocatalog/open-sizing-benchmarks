#!/usr/bin/env python3
"""Validate all CSV reference datasets against their JSON Schemas and regenerate summary.json."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SCHEMA_DIR = ROOT / "schemas"


def cast_value(raw: str, prop_schema: dict):
    t = prop_schema["type"]
    if t == "integer":
        return int(raw)
    if t == "number":
        return float(raw)
    return raw


def validate_row(row: dict, schema: dict, filename: str, idx: int):
    props = schema["properties"]
    required = set(schema["required"])
    keys = set(row.keys())
    if keys != required:
        raise ValueError(f"{filename} row {idx}: columns {sorted(keys)} != expected {sorted(required)}")

    typed = {}
    for k, v in row.items():
        p = props[k]
        val = cast_value(v, p)
        if "enum" in p and val not in p["enum"]:
            raise ValueError(f"{filename} row {idx}: {k}={val!r} not in {p['enum']}")
        if "minimum" in p and val < p["minimum"]:
            raise ValueError(f"{filename} row {idx}: {k}={val} < {p['minimum']}")
        if "maximum" in p and val > p["maximum"]:
            raise ValueError(f"{filename} row {idx}: {k}={val} > {p['maximum']}")
        if "exclusiveMinimum" in p and val <= p["exclusiveMinimum"]:
            raise ValueError(f"{filename} row {idx}: {k}={val} <= {p['exclusiveMinimum']}")
        if "minLength" in p and len(str(val)) < p["minLength"]:
            raise ValueError(f"{filename} row {idx}: {k} shorter than {p['minLength']}")
        typed[k] = val
    return typed


def main():
    summary = {"datasets": {}, "total_rows": 0}
    for csv_path in sorted(DATA_DIR.glob("*.csv")):
        schema_path = SCHEMA_DIR / f"{csv_path.stem}.schema.json"
        if not schema_path.exists():
            raise FileNotFoundError(f"Missing schema for {csv_path.name}")
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        with csv_path.open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            rows = [validate_row(r, schema, csv_path.name, i) for i, r in enumerate(reader, start=2)]

        # Domain-specific cross-field assertions
        if csv_path.stem == "footwear-size-conversion":
            for r in rows:
                assert round(r["mondopoint_cm"] * 10) == r["mondopoint_mm"], f"mm/cm mismatch: {r}"
        elif csv_path.stem == "bag-device-capacity-matrix":
            for r in rows:
                assert r["min_bag_interior_width_cm"] > r["device_width_cm"]
                assert r["min_bag_interior_height_cm"] > r["device_height_cm"]
                assert r["min_bag_interior_depth_cm"] > r["device_depth_cm"]

        summary["datasets"][csv_path.stem] = {
            "file": f"data/{csv_path.name}",
            "schema": f"schemas/{schema_path.name}",
            "rows": len(rows),
            "columns": list(rows[0].keys()) if rows else [],
        }
        summary["total_rows"] += len(rows)

    out_path = ROOT / "summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Validated {len(summary['datasets'])} datasets ({summary['total_rows']} total rows) -> summary.json")


if __name__ == "__main__":
    main()
