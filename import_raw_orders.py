import csv
from pathlib import Path
import sqlite3

with open("data/orders_dirty.csv", mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    raw_order = list(reader)
    
    print("Raw Orders:", raw_order[:3])
    print(f"Total raw orders read: {len(raw_order)}")
    
raw_order_rows = [
    (
        o["order_id"],
        o["product_id"],
        o["quantity"],
        o["unit_price"],
        o["order_date"],
    )
    for o in raw_order
]

db_path = Path("data/retail.db")

if not db_path.exists():
    raise FileNotFoundError("Please run 'init_database.py' first.")

conn = sqlite3.connect(db_path)

try:
    with conn:
        conn.executemany(
            """
            INSERT INTO RawOrders (order_id, product_id, quantity, unit_price, order_date)
            VALUES (?, ?, ?, ?, ?)
            """,
            raw_order_rows
        )
        
        count = conn.execute(
            "SELECT COUNT(*) FROM RawOrders"
        ).fetchone()[0]
        
        print(f"Raw Orders in database: {count}")
finally:
    conn.close()