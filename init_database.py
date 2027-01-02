import sqlite3
from pathlib import Path

db_path = Path("data/retail.db")

if db_path.exists():
    raise FileExistsError(f"Database file '{db_path}' already exists. Please remove it before running this script.")

conn = sqlite3.connect(db_path)

try:
    conn.execute("PRAGMA foreign_keys = ON;")
    schema = Path(
        "sql/01_create_tables.sql"
    ).read_text(encoding="utf-8")
    
    conn.executescript(schema)
    
    print("Database and tables created successfully.")
finally:
    conn.close()
    
    