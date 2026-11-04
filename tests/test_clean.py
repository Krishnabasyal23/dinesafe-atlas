import pandas as pd

from src.clean import categorize, clean


def test_old_and_new_codes_merge():
    assert categorize("05. MAINTENANCE / SANITATION OF NON-FOOD CONTACT SURFACES / EQUIPMENT") == categorize(
        "5C. Proper maintenance / washing of rooms (including washrooms)"
    )
    assert categorize("08. PEST CONTROL") == categorize("8A. Adequate pest control")


def test_admin_and_missing():
    assert categorize("A. OPERATOR FAIL TO MEET ADMINISTRATIVE REQUIREMENTS OF") == categorize(
        "ADMINISTRATIVE REQUIREMENTS"
    )
    assert categorize(float("nan")) is None


def test_grain_one_row_per_inspection():
    raw = pd.DataFrame(
        {
            "estId": ["a", "a", "b"],
            "inspectionDate": ["2026-01-01", "2026-01-01", "2026-01-01"],
            "inspectionStatus": ["Conditional Pass", "Conditional Pass", "Pass"],
            "deficiencyDesc": ["08. PEST CONTROL", "8A. Adequate pest control", None],
            "severity": ["S - Significant", "M - Minor", None],
        }
    )
    insp, defs = clean(raw)
    assert len(insp) == 2 and len(defs) == 2
    assert insp.set_index("inspection_id").loc["b|2026-01-01", "n_deficiencies"] == 0
