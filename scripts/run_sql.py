"""Run a .sql file on the practice dataset in SQLite and print each result.

Usage: python3 scripts/run_sql.py scripts/chapter-3/vendor_quality_checks.sql
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"

if len(sys.argv) != 2:
    sys.exit(__doc__)
tables = sorted(DATA.glob("*.csv"))
if not tables:
    sys.exit("No data found. Run scripts/chapter-1/generate_dataset.py first.")

db = sqlite3.connect(":memory:")
for table in tables:
    pd.read_csv(table).to_sql(table.stem, db, index=False)

for query in Path(sys.argv[1]).read_text().split(";"):
    if not query.strip():
        continue
    print(query.strip() + ";")
    result = pd.read_sql_query(query, db)
    print(f"-> {len(result)} rows")
    if len(result):
        print(result.head(20).to_string(index=False))
    print()
