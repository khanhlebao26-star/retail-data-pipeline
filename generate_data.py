import random
import csv
from datetime import datetime, timedelta
from pathlib import Path

def generate_products(count, seed=42):
    catalog = [
        ("Keyboard", "Accessories"),
        ("Mouse", "Accessories"),
        ("Monitor", "Electronics"),
        ("Desk", "Furniture"),
        ("Chair", "Furniture"),
    ]
    
    rng = random.Random(seed)
    products = []
    
    for i in range(1, count + 1):
        name, category = rng.choice(catalog)
        product_id = f"P{i:04d}"
        price = rng.randint(50000, 10000000)
        
        products.append({
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": price
        })

    return products

def generate_orders(products, count, seed=42):
    rng = random.Random(seed)
    orders = []
    start_date = datetime(2026, 1, 1)
    
    for i in range(1, count + 1):
        product = rng.choice(products)
        
        order_id = f"O{i:04d}"
        product_id = product["product_id"]
        unit_price = product["price"]
        
        order_date = start_date + timedelta(days=rng.randint(0, 364))
        order_date = order_date.date().isoformat()
        
        quantity = rng.randint(1, 5)
        orders.append({
            "order_id": order_id,
            "product_id": product_id,
            "unit_price": unit_price,
            "order_date": order_date,
            "quantity": quantity
        })
    
    return orders

def export_csv(rows, file_path):
    if not rows:
        raise ValueError("No data to export.")
    
    headers = rows[0].keys()
    
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    
    with open(file=file_path, mode='w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    products = generate_products(20)
    orders = generate_orders(products, 1000)
    
    print(products[:3])
    print(f"Total products generated: {len(products)}")
    
    print(orders[:3])
    print(f"Total orders generated: {len(orders)}")
    
    export_csv(products, "data/products.csv")
    export_csv(orders, "data/orders.csv")
    
    print("CSV files exported successfully.")