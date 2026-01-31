import pandas as pd
import sqlite3

# Load CSV
orders = pd.read_csv("orders.csv")

# Load JSON
users = pd.read_json("users.json")

# Load SQL file into SQLite
conn = sqlite3.connect("restaurants.db")
with open("restaurants.sql", "r", encoding="utf-8") as f:
    conn.executescript(f.read())

restaurants = pd.read_sql("SELECT * FROM restaurants", conn)

# Merge datasets
merged = orders.merge(users, on="user_id", how="left")
final_df = merged.merge(restaurants, on="restaurant_id", how="left")

# Save final dataset
final_df.to_csv("final_food_delivery_dataset.csv", index=False)

print("✅ Final dataset created!")
print(final_df.head())


df = pd.read_csv("final_food_delivery_dataset.csv")

df[df["membership"] == "Gold"] \
  .groupby("city")["total_amount"] \
  .sum() \
  .sort_values(ascending=False)