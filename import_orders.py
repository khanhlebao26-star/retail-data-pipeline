import csv
from pathlib import Path
import sqlite3

with open("data/orders.csv", mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    orders = list(reader)
    
    print("Orders:", orders[:3])
    print(f"Total orders read: {len(orders)}")
    
order_rows = [
    (
        o["order_id"],
        o["product_id"],
        int(o["unit_price"]),
        int(o["quantity"]),
        o["order_date"],
    )
    for o in orders
]

db_path = Path("data/retail.db")
if not db_path.exists():
    raise FileNotFoundError("Please run 'init_database.py' first.")

conn = sqlite3.connect(db_path)

try:
    conn.execute("PRAGMA foreign_keys = ON;")
    
    with conn:
        conn.executemany(
            """
            INSERT INTO Orders (order_id, product_id, unit_price, quantity, order_date)
            VALUES (?, ?, ?, ?, ?)
            """,
            order_rows
        )
        
    print("Orders imported successfully.")

    count = conn.execute(
        "SELECT COUNT(*) FROM Orders"
    ).fetchone()[0]
    
    print(f"Orders in database: {count}")
finally:
    conn.close()