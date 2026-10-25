# Data

`raw/` is gitignored and never edited. Recreate it with `python src/fetch_data.py`.

- Source: City of Toronto Open Data, DineSafe (CSV resource). The catalogue entry does not state a licence, so check the dataset page before redistributing any data.
- Extract used: downloaded 2026-10-25, 123,627 rows, inspection dates 2023-11-10 to 2026-10-24.
- Grain: one row per deficiency within an inspection; inspections with no deficiency have one row.
