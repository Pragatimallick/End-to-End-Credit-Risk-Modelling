from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "credit_risk_project.db"

connection = sqlite3.connect(DB_PATH)

tables = ["customers", "loans", "macroeconomic", "repayments"]

for table in tables:
    count = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count:,} rows")

connection.close()