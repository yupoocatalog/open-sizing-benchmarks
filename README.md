# Open Sizing & Carry Benchmarks (CC BY 4.0)

Clean, machine-readable, verifiable public reference tables covering international footwear sizing, football boot outsole codes, flat-lay garment measurement benchmarks, and bag interior device-clearance dimensions.

Published under **Creative Commons Attribution 4.0 International (CC BY 4.0)** by [Yupoo Catalog](https://yupooo.net/en) to support transparent sizing comparisons across e-commerce guides, open-source converters, and multilingual catalog documentation.

## Datasets Included

| Dataset | Schema | Description |
|---|---|---|
| [`data/footwear-size-conversion.csv`](data/footwear-size-conversion.csv) | [`footwear-size-conversion.schema.json`](schemas/footwear-size-conversion.schema.json) | ISO 9407 Mondopoint (CM/MM) to EU, UK, US Men, and US Women footwear size reference table |
| [`data/football-soleplate-surfaces.csv`](data/football-soleplate-surfaces.csv) | [`football-soleplate-surfaces.schema.json`](schemas/football-soleplate-surfaces.schema.json) | Standardized football outsole codes (`FG`, `AG`, `TF`, `IC`, `SG`, `MG`), stud types, and pitch compatibility |
| [`data/apparel-flat-lay-benchmarks.csv`](data/apparel-flat-lay-benchmarks.csv) | [`apparel-flat-lay-benchmarks.schema.json`](schemas/apparel-flat-lay-benchmarks.schema.json) | Reference flat-lay garment measurements (chest width, length, shoulder, tolerance) across T-shirts, hoodies, and down jackets |
| [`data/bag-device-capacity-matrix.csv`](data/bag-device-capacity-matrix.csv) | [`bag-device-capacity-matrix.schema.json`](schemas/bag-device-capacity-matrix.schema.json) | Typical consumer device dimensions vs. minimum recommended bag interior width, height, and depth |

## Reproduce Validation & Summary

Requires only Python 3 standard library (no external packages):

```bash
python3 scripts/validate_and_summarize.py
```

## Scope & Data Transparency

This repository contains **only public, static industry reference facts** (standardized sizing systems, outsole classifications, and generic carry dimensions). It contains zero private merchant records, zero user data, and zero proprietary catalog inventories.

## Attribution & Citation (CC BY 4.0)

You are free to copy, redistribute, transform, and build upon these datasets for any purpose with attribution:

> Data source: *Open Sizing & Carry Benchmarks* by [Yupoo Catalog](https://yupooo.net/en) (CC BY 4.0) — companion references at [Buying & Sizing Guide](https://yupooo.net/en/guides/how-to-buy-from-yupoo), [Category Directory](https://yupooo.net/en/categories), and [Open Methodology Docs](https://yupoocatalog.github.io/).

## Companion Utility

- [`yupoocatalog/size-unit-kit`](https://github.com/yupoocatalog/size-unit-kit) — Zero-dependency MIT JavaScript/Node.js converter & CLI implementing these tables.
