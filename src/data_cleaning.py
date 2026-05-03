import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

# Load raw data
orders = pd.read_csv("data/raw/orders.csv")

# Basic cleaning
orders.dropna(inplace=True)

# Add priority column (simulate business logic)
orders["priority"] = orders["quantity"].apply(lambda x: "High" if x >= 4 else "Normal")

# Add estimated delivery days
orders["estimated_days"] = orders["priority"].apply(lambda x: 2 if x == "High" else 4)

# Save cleaned data
orders.to_csv("data/processed/orders_cleaned.csv", index=False)

print("✅ Data cleaned successfully!")
