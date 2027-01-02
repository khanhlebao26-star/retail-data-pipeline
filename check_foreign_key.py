import sqlite3
from pathlib import Path

conn = sqlite3.connect(":memory:")
conn.execute("PRAGMA foreign_keys = ON;")

schema = Path("sql/01_create_tables.sql").read_text(encoding="utf-8")
conn.executescript(schema)

print("Table created successfully.")

test_sql = Path("sql/tests/test_foreign_key.sql").read_text(encoding="utf-8")

try:
    conn.executescript(test_sql)
except sqlite3.IntegrityError as e:
    if "FOREIGN KEY constraint failed" not in str(e):
        raise
    print("Foreign key correctly rejected the invalid order.")
else:
    raise AssertionError("Invalid order was unexpectedly accepted.")    

print("Orders:", conn.execute("SELECT * FROM Orders").fetchall())

conn.close()