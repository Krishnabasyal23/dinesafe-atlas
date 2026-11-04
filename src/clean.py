"""Clean the raw DineSafe CSV into an inspection table and a deficiency table (SQLite).

Raw grain is one row per deficiency; the analysis grain is one inspection
(estId + inspectionDate). Two coding schemes for deficiencyDesc (01-09 old,
1A-9A new) are merged into common categories.
"""
import pathlib
import re
import sqlite3
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "processed" / "dinesafe.sqlite"

# Category by the numeric part of the code: "05." and "5C." both mean 5.
CATEGORIES = {
    "1": "Food temperature control / processing",
    "2": "Food protection from contamination",
    "3": "Employee hygiene and handwashing",
    "4": "Food-contact surface and equipment sanitation",
    "5": "Non-food-contact maintenance and sanitation",
    "6": "Sanitary facilities",
    "7": "Waste storage and removal",
    "8": "Pest control",
    "9": "Conditions for closure",
}
ADMIN = "Administrative requirements"
HPPA = "Health Protection and Promotion Act"


def categorize(desc):
    """Map a raw deficiencyDesc to a common category (None for no deficiency)."""
    if pd.isna(desc):
        return None
    m = re.match(r"\s*0?([1-9])[A-Z]?\.", desc)
    if m:
        return CATEGORIES[m.group(1)]
    if re.match(r"\s*[AB]\.", desc) or desc.upper().startswith("ADMINISTRATIVE"):
        return ADMIN
    if re.match(r"\s*D\.", desc):
        return HPPA
    return "Unmapped"


def clean(raw: pd.DataFrame):
    df = raw.copy()
    df["inspection_date"] = pd.to_datetime(df["inspectionDate"]).dt.date.astype(str)
    df["inspection_id"] = df["estId"] + "|" + df["inspection_date"]
    df["category"] = df["deficiencyDesc"].map(categorize)
    df["severity_code"] = df["severity"].str[0]

    # Only the fields the analysis needs; no names or addresses in the output.
    defs = df.loc[df["category"].notna(), ["inspection_id", "category", "severity_code"]]
    defs = defs.reset_index(drop=True)

    insp = df.groupby("inspection_id").agg(
        inspection_date=("inspection_date", "first"),
        status=("inspectionStatus", "first"),
        n_deficiencies=("category", "count"),
    ).reset_index()
    return insp, defs


def main(csv: str) -> None:
    insp, defs = clean(pd.read_csv(csv))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(OUT) as con:
        insp.to_sql("inspections", con, if_exists="replace", index=False)
        defs.to_sql("deficiencies", con, if_exists="replace", index=False)
    print(f"{len(insp)} inspections, {len(defs)} deficiencies -> {OUT}")


if __name__ == "__main__":
    main(sys.argv[1])
