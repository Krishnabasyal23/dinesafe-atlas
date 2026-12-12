"""Run every query in sql/ against the cleaned database and save each result to reports/<name>.csv."""
import pathlib
import sqlite3
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "processed" / "dinesafe.sqlite"
SQL = ROOT / "sql"
REPORTS = ROOT / "reports"


def run_all(con, out_dir=REPORTS):
    out_dir.mkdir(parents=True, exist_ok=True)
    results = {}
    for path in sorted(SQL.glob("*.sql")):
        df = pd.read_sql_query(path.read_text(encoding="utf-8"), con)
        df.to_csv(out_dir / f"{path.stem}.csv", index=False)
        results[path.stem] = df
    return results


def main(db=DB):
    with sqlite3.connect(db) as con:
        for name, df in run_all(con).items():
            print(f"\n== {name}\n{df.to_string(index=False)}")


if __name__ == "__main__":
    main(*sys.argv[1:])
