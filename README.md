# Open Sizing & Carry Benchmarks (CC BY 4.0)

Clean, machine-readable, JSON-Schema-validated public reference tables covering international footwear sizing, football boot outsole compatibility, flat-lay garment grading benchmarks, bag interior device-clearance dimensions, and watch case-to-wrist sizing proportions.

Published under **Creative Commons Attribution 4.0 International (CC BY 4.0)** by [Yupoo Catalog](https://yupooo.net/en) to support transparent sizing comparisons across e-commerce guides, open-source converters, research notebooks, and multilingual catalog documentation.

## Datasets Included (v1.1.0 — 6 Tables, 206 Validated Rows)

| Dataset | Rows | Schema | Description |
|---|---:|---|---|
| [`data/footwear-size-conversion.csv`](data/footwear-size-conversion.csv) | 32 | [`footwear-size-conversion.schema.json`](schemas/footwear-size-conversion.schema.json) | ISO 9407 Mondopoint (CM/MM) to EU (34–50 including half sizes), UK, US Men, and US Women reference table |
| [`data/football-soleplate-surfaces.csv`](data/football-soleplate-surfaces.csv) | 6 | [`football-soleplate-surfaces.schema.json`](schemas/football-soleplate-surfaces.schema.json) | Standardized football outsole codes (`FG`, `AG`, `TF`, `IC`, `SG`, `MG`), stud types, and pitch compatibility |
| [`data/football-pitch-soleplate-matrix.csv`](data/football-pitch-soleplate-matrix.csv) | 36 | [`football-pitch-soleplate-matrix.schema.json`](schemas/football-pitch-soleplate-matrix.schema.json) | 6×6 pitch surface vs. outsole compatibility, traction level, and joint-stress risk matrix |
| [`data/apparel-flat-lay-benchmarks.csv`](data/apparel-flat-lay-benchmarks.csv) | 90 | [`apparel-flat-lay-benchmarks.schema.json`](schemas/apparel-flat-lay-benchmarks.schema.json) | Graded flat-lay garment measurements (`XS`–`XXL`) across 8 apparel types (T-shirts, polos, shirts, crewnecks, hoodies, jackets, down jackets, coats) and 15 fit profiles |
| [`data/bag-device-capacity-matrix.csv`](data/bag-device-capacity-matrix.csv) | 18 | [`bag-device-capacity-matrix.schema.json`](schemas/bag-device-capacity-matrix.schema.json) | Consumer electronics and travel item dimensions vs. minimum recommended bag interior width, height, and depth |
| [`data/watch-case-wrist-fit.csv`](data/watch-case-wrist-fit.csv) | 24 | [`watch-case-wrist-fit.schema.json`](schemas/watch-case-wrist-fit.schema.json) | Watch case diameter (34–44 mm) and lug-to-lug proportions mapped across 4 wrist circumference ranges |

## Reproduce Validation & Summary

Requires only Python 3 standard library (no external packages):

```bash
python3 scripts/validate_and_summarize.py
```

The validator checks:
- Exact column match and JSON Schema type/enum/range constraints for every row;
- Monotonic EU / Mondopoint progression and exact `mm = round(cm * 10)` consistency;
- Strict interior bag clearance (`min_bag_interior > device`) across all three axes;
- Monotonic flat-lay garment chest and length grading from `XS` through `XXL` per `(garment_type, fit_profile)` group;
- Watch lug-to-lug > case diameter and valid wrist circumference intervals.

## Scope & Data Transparency

This repository contains **only public, static industry reference facts** (standardized sizing systems, outsole classifications, generic garment grading profiles, carry dimensions, and watch proportion heuristics). It contains zero private merchant records, zero user data, and zero proprietary catalog inventories.

## Attribution & Citation (CC BY 4.0)

Machine-readable citation metadata is provided in [`CITATION.cff`](CITATION.cff) and [`datapackage.json`](datapackage.json). You are free to copy, redistribute, transform, and build upon these datasets for any purpose with attribution:

> Data source: *Open Sizing & Carry Benchmarks* (v1.1.0) by [Yupoo Catalog](https://yupooo.net/en) (CC BY 4.0) — companion references at [Buying & Sizing Guide](https://yupooo.net/en/guides/how-to-buy-from-yupoo), [Category Directory](https://yupooo.net/en/categories), and [Open Methodology Docs](https://yupoocatalog.github.io/).

## Companion Utility

- [`yupoocatalog/size-unit-kit`](https://github.com/yupoocatalog/size-unit-kit) — Zero-dependency MIT JavaScript/Node.js converter & CLI implementing core conversion rules.
