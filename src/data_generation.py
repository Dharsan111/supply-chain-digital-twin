import pandas as pd
import random
import os

os.makedirs("data/raw", exist_ok=True)

# Products
products = pd.DataFrame({
    "product_id": range(1, 6),
    "name": ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
})

# Warehouses
warehouses = pd.DataFrame({
    "warehouse_id": [1, 2, 3],
    "location": ["Chennai", "Mumbai", "Delhi"],
    "capacity": [100, 120, 150]
})

# Inventory
inventory = pd.DataFrame({
    "warehouse_id": [random.choice(warehouses["warehouse_id"]) for _ in range(20)],
    "product_id": [random.choice(products["product_id"]) for _ in range(20)],
    "stock": [random.randint(10, 50) for _ in range(20)]
})

# Orders
orders = pd.DataFrame({
    "order_id": range(1, 51),
    "product_id": [random.choice(products["product_id"]) for _ in range(50)],
    "quantity": [random.randint(1, 5) for _ in range(50)],
    "destination": [random.choice(["Chennai", "Mumbai", "Delhi"]) for _ in range(50)]
})

# Save files
products.to_csv("data/raw/products.csv", index=False)
warehouses.to_csv("data/raw/warehouses.csv", index=False)
inventory.to_csv("data/raw/inventory.csv", index=False)
orders.to_csv("data/raw/orders.csv", index=False)

print("✅ Data generated successfully!")
