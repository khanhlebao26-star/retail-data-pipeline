import csv
from pathlib import Path

import sqlite3

with open("data/products.csv", mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    products = list(reader)
    
    print("Products:", products[:3])
    print(f"Total products read: {len(products)}")
    
product_rows = [
    (
        p["product_id"],
        p["name"],
        p["category"],
        int(p["price"]),
    )
    for p in products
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
            INSERT INTO Products (product_id, name, category, price)
            VALUES (?, ?, ?, ?)
            """
            , product_rows
        )
    print("Products imported successfully.")
    
    count = conn.execute("SELECT COUNT(*) FROM Products").fetchone()[0]
    
    print(f"Products in database: {count}")
    
finally:
    conn.close()
    