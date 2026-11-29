import pandas as pd
import sqlite3
import os

# File paths
csv_file = "data/cleaned_infrastructure.csv"
db_file = "database/infrastructure.db"

# Check whether cleaned CSV exists
if not os.path.exists(csv_file):
    raise FileNotFoundError(f"Dataset not found: {csv_file}")

# Load cleaned dataset
df = pd.read_csv(csv_file)

# Connect to SQLite database
connection = sqlite3.connect(db_file)

# Store data in database table
df.to_sql(
    "cloud_resources",
    connection,
    if_exists="replace",
    index=False
)

# Verify stored records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM cloud_resources")
total_records = cursor.fetchone()[0]

print("Database created successfully!")
print("Database name:", db_file)
print("Table name: cloud_resources")
print("Total records stored:", total_records)

# Close connection
connection.close()