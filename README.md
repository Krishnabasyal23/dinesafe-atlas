# DineSafe Atlas

[![Tests](https://github.com/Krishnabasyal23/dinesafe-atlas/actions/workflows/test.yml/badge.svg)](https://github.com/Krishnabasyal23/dinesafe-atlas/actions/workflows/test.yml)

Which kinds of problems separate a conditional pass from a pass in Toronto restaurant inspections? This project answers that one question from the City of Toronto's public DineSafe data.

![Share of inspections citing each category, pass vs conditional pass](reports/category_by_outcome.png)

## The answer

No inspection with a pest control or food temperature finding got a plain pass: those findings appear in 42% and 24% of conditional passes and in none of the 32,407 passes that had any deficiency. Food protection, employee hygiene and food-contact sanitation each show up in about 43% of conditional passes, three to six times their rate in passes, while general maintenance and cleaning is the most common finding everywhere and is actually more common in passes (82%) than in conditional passes (69%).

## Data

- Source: City of Toronto Open Data, DineSafe (CSV). Downloaded 2026-10-25: 123,627 rows covering inspections from 2023-11-10 to 2026-10-24.
- The catalogue entry does not state a licence, so the raw file is not redistributed here. `src/fetch_data.py` downloads it.
- Raw rows are one per deficiency. Cleaned, that is 82,949 inspections (establishment + date) and 78,028 deficiencies.

## Cleaning decisions

- The unit of analysis is the inspection, not the row, so an inspection with many findings counts once per category.
- The city uses two coding schemes for deficiencies (01–09 and 1A–9A). Both map to the same nine categories plus administrative and HPPA codes; none are left unmapped.
- Rows with no deficiency are real clean inspections, not missing data (about 37% of rows).
- Names, addresses and establishment details are dropped during cleaning. Results are only reported by category, never by restaurant.

## Queries (`sql/`)

1. `01_outcomes.sql`: inspections by outcome. 93.9% pass, 6.0% conditional pass, 0.1% closed.
2. `02_category_by_outcome.sql`: the main question, the share of pass and conditional-pass inspections citing each category.
3. `03_severity_mix.sql`: how severe each category's citations are (minor, significant, crucial).
4. `04_serious_findings_in_conditional.sql`: which categories supply the significant or crucial finding in a conditional pass.
5. `05_conditional_rate_by_year.sql`: the conditional-pass rate rose each year, from 5.2% in 2024 to 6.8% in 2026.

Each result is saved to `reports/` as CSV.

## Re-run it

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python src/fetch_data.py
.venv/Scripts/python -m src.clean data/raw/dinesafe_<date>.csv
.venv/Scripts/python -m src.analyze
.venv/Scripts/python -m src.chart
.venv/Scripts/python -m pytest
```

A fresh download will include newer inspections, so the numbers will move a little.

## Limitations

- A conditional pass is issued when an inspector finds a significant or crucial problem, so some of the link is built in. Pest control and food-contact sanitation citations are 100% "significant" and temperature control is 98.5% "crucial" (`03_severity_mix.sql`), which is why they never appear in a plain pass. The finding describes how the rules play out; it doesn't say what causes bad inspections.
- Higher-risk premises are inspected more often, so they are over-represented among inspections.
- The yearly rise in conditional passes could come from changes in inspection practice as easily as from restaurants getting worse; this data can't tell them apart.
- The HPPA category (8 citations in three years) is left off the chart because there is too little of it to say anything.

## Licence

The code is under the [MIT licence](LICENSE). It does not cover the City of Toronto data, which is not redistributed here.
