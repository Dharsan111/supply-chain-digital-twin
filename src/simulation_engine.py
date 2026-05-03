import pandas as pd
import random
import os

os.makedirs("outputs", exist_ok=True)

# Load data
orders = pd.read_csv("data/processed/orders_cleaned.csv")
inventory = pd.read_csv("data/raw/inventory.csv")

# Warehouse mapping
warehouse_map = {1: "Chennai", 2: "Mumbai", 3: "Delhi"}
warehouses = ["Chennai", "Mumbai", "Delhi"]

# Distance map (simulated)
distance_map = {
    ("Chennai", "Chennai"): 1,
    ("Mumbai", "Mumbai"): 1,
    ("Delhi", "Delhi"): 1,
    ("Chennai", "Mumbai"): 5,
    ("Chennai", "Delhi"): 6,
    ("Mumbai", "Chennai"): 5,
    ("Mumbai", "Delhi"): 4,
    ("Delhi", "Chennai"): 6,
    ("Delhi", "Mumbai"): 4
}

results = []

for _, row in orders.iterrows():

    destination = row["destination"]

    # Inventory check
    available = inventory[
        (inventory["product_id"] == row["product_id"]) &
        (inventory["stock"] >= row["quantity"])
    ]["warehouse_id"].tolist()

    if available:
        possible_warehouses = [warehouse_map[w] for w in available]

        assigned_warehouse = min(
            possible_warehouses,
            key=lambda w: distance_map[(w, destination)]
        )

        base_delay = distance_map[(assigned_warehouse, destination)]
        delay = max(0, base_delay + random.randint(-1, 2))

        if delay <= 1:
            status = "On-Time"
        elif delay <= 3:
            status = "Delayed"
        else:
            status = "Critical Delay"

    else:
        assigned_warehouse = "Out of Stock"
        delay = 5
        status = "Critical Delay"

    results.append({
        "order_id": row["order_id"],
        "product_id": row["product_id"],
        "warehouse": assigned_warehouse,
        "destination": destination,
        "priority": row["priority"],
        "estimated_days": row["estimated_days"],
        "delay_days": delay,
        "status": status
    })

df = pd.DataFrame(results)

df.to_csv("outputs/simulation_results.csv", index=False)

print("✅ Simulation completed!")
print("Rows:", len(df))
