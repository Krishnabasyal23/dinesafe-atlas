"""The main query must count inspections, not deficiency rows."""
import sqlite3

import pandas as pd

from src.analyze import SQL


def make_db():
    con = sqlite3.connect(":memory:")
    pd.DataFrame({
        "inspection_id": ["a", "b", "c", "d", "e"],
        "inspection_date": ["2025-01-01"] * 5,
        "status": ["Pass", "Pass", "Pass", "Conditional Pass", "Conditional Pass"],
        "n_deficiencies": [3, 1, 0, 1, 2],
    }).to_sql("inspections", con, index=False)
    pd.DataFrame({
        # "a" cites Pest three times; it must still count as one inspection.
        "inspection_id": ["a", "a", "a", "b", "d", "e", "e"],
        "category": ["Pest", "Pest", "Pest", "Waste", "Pest", "Waste", "Pest"],
        "severity_code": ["S", "S", "S", "M", "S", "M", "S"],
    }).to_sql("deficiencies", con, index=False)
    return con


def test_category_shares_use_inspection_denominators():
    con = make_db()
    df = pd.read_sql_query((SQL / "02_category_by_outcome.sql").read_text(), con).set_index("category")
    # Pass with a deficiency: a, b (c has none). Pest in a only -> 50%. Conditional: d, e both Pest -> 100%.
    assert df.loc["Pest", "pct_pass"] == 50.0
    assert df.loc["Pest", "pct_conditional"] == 100.0
    assert df.loc["Pest", "ratio"] == 2.0
    assert df.loc["Waste", "pct_conditional"] == 50.0


def test_serious_findings_only_count_s_or_c():
    con = make_db()
    df = pd.read_sql_query((SQL / "04_serious_findings_in_conditional.sql").read_text(), con).set_index("category")
    assert df.loc["Pest", "conditional_inspections"] == 2
    assert "Waste" not in df.index  # only an M citation in a conditional pass
