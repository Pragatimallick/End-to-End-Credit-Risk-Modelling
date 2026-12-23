from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "credit_risk_project.db"

file_path = DATA_DIR / "repayments_clean.csv"

if not file_path.exists():
    raise FileNotFoundError(f"File not found: {file_path}")

df = pd.read_csv(file_path)

connection = sqlite3.connect(DB_PATH)

try:
    df.to_sql(
        "repayments",
        connection,
        if_exists="append",
        index=False
    )

    connection.commit()

    count = connection.execute(
        "SELECT COUNT(*) FROM repayments"
    ).fetchone()[0]

    print("Repayments imported successfully!")
    print(f"Rows imported: {len(df):,}")
    print(f"Total rows in database: {count:,}")

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()