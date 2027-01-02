import sqlite3
from pathlib import Path

db_path = Path("data/retail.db")

if not db_path.exists():
    raise FileNotFoundError("Database not found")

conn = sqlite3.connect(db_path)

try:
    sql = Path("sql/03_aggregation.sql").read_text(encoding="utf-8")
    
    for query in sql.split(";"):
        if query.strip():
            rows = conn.execute(query).fetchall()
            
            print("\nQuery:", query.strip())
            print("Results:", rows[:5])
            print("Total rows:", len(rows))
finally:
    conn.close()