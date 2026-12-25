
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "credit_risk_project.db"

connection = sqlite3.connect(DB_PATH)

query = """
SELECT
    COUNT(*) AS total_loans,
    SUM(
        CASE WHEN m.month IS NULL THEN 1 ELSE 0 END
    ) AS unmatched_macro
FROM loans l
LEFT JOIN macroeconomic m
ON strftime('%Y-%m', l.loan_origination_date)
   = strftime('%Y-%m', m.month);
"""

result = connection.execute(query).fetchone()

print("Total loans:", result[0])
print("Unmatched macroeconomic records:", result[1])

connection.close()
