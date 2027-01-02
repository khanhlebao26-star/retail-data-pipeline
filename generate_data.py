import random
import csv
from datetime import datetime, timedelta
from pathlib import Path
from collections import Counter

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

def generate_orders_dirty(orders, error_rate=0.05, seed=42):
    rng = random.Random(seed)
    dirty_orders = [order.copy() for order in orders]
    
    error_count = int(len(dirty_orders) * error_rate)
    error_indices = rng.sample(range(len(dirty_orders)), error_count)
    
    error_index_set = set(error_indices)
    clean_indices = [i for i in range(len(dirty_orders)) if i not in error_index_set]
        
    error_types = [
        "invalid_quantity",
        "invalid_price",
        "invalid_product",
        "invalid_date",
        "missing_id",
        "duplicate_id",
    ]
    
    for i in error_indices:
        order = dirty_orders[i]
        error_type = rng.choice(error_types)
        
        if error_type == "invalid_quantity":
            order["quantity"] = 0
        elif error_type == "invalid_price":
            order["unit_price"] = -50000
        elif error_type == "invalid_product":
            order["product_id"] = "P_INVALID"
        elif error_type == "invalid_date":
            order["order_date"] = "2026-13-45"
        elif error_type == "missing_id":
            order["order_id"] = None
        elif error_type == "duplicate_id":
            if not clean_indices:
                raise ValueError("No clean orders available for duplicate IDs.")
            source_index = rng.choice(clean_indices)
            order["order_id"] = dirty_orders[source_index]["order_id"]
            
    return dirty_orders
        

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
    dirty_orders = generate_orders_dirty(orders)
    
    print(products[:3])
    print(f"Total products generated: {len(products)}")
    
    print(orders[:3])
    print(f"Total orders generated: {len(orders)}")
    
    print(f"Total dirty orders generated: {len(dirty_orders)}")
    
    changed_count = sum(
        1 for clean, dirty in zip(orders, dirty_orders)
        if clean != dirty
    )
    
    print(f"Changed orders: {changed_count}")
    
    order_ids = [
        order["order_id"]
        for order in dirty_orders
        if order["order_id"] is not None
    ]
    
    counts = Counter(order_ids)
    
    duplicate_ids = {
        order_id: count
        for order_id, count in counts.items()
        if count > 1
    }
    
    print("Duplicate IDs:", duplicate_ids)
    
    export_csv(products, "data/products.csv")
    export_csv(orders, "data/orders.csv")
    export_csv(dirty_orders, "data/orders_dirty.csv")
    
    print("CSV files exported successfully.")