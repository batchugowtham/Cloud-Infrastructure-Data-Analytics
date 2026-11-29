import pandas as pd
import sqlite3
import os

# Database connection
db_file = "database/infrastructure.db"

connection = sqlite3.connect(db_file)

# Load data from SQLite
df = pd.read_sql_query(
    "SELECT * FROM cloud_resources",
    connection
)

connection.close()

# Overall analytics
print("\nCLOUD INFRASTRUCTURE ANALYTICS")
print("=" * 40)

print("\nTotal Resources:", df["resource_id"].nunique())

print("\nAverage CPU Usage:")
print(round(df["cpu_percent"].mean(), 2), "%")

print("\nAverage Memory Usage:")
print(round(df["memory_percent"].mean(), 2), "%")

print("\nAverage Uptime:")
print(round(df["uptime_percent"].mean(), 2), "%")

print("\nTotal Infrastructure Cost:")
print("₹", round(df["cost_inr"].sum(), 2))

print("\nAverage Infrastructure Cost:")
print("₹", round(df["cost_inr"].mean(), 2))

# Service-wise cost analysis
print("\nSERVICE-WISE COST ANALYSIS")
print("=" * 40)

service_cost = df.groupby("service")["cost_inr"].sum()

print(service_cost.round(2))

# Region-wise cost analysis
print("\nREGION-WISE COST ANALYSIS")
print("=" * 40)

region_cost = df.groupby("region")["cost_inr"].sum()

print(region_cost.round(2))

# Save analytics results
os.makedirs("outputs/analytics", exist_ok=True)

service_cost.to_csv(
    "outputs/analytics/service_cost.csv"
)

region_cost.to_csv(
    "outputs/analytics/region_cost.csv"
)

print("\nAnalytics completed successfully!")
print("Results saved in outputs/analytics/")