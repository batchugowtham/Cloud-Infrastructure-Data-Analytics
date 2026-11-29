import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Create data folder if it does not exist
os.makedirs("data", exist_ok=True)

# Number of records
NUM_RECORDS = 720

# Cloud infrastructure details
services = ["EC2", "S3", "RDS", "Lambda", "CloudFront"]
regions = ["us-east-1", "ap-south-1", "eu-west-1"]

data = []

start_time = datetime.now() - timedelta(days=30)

for i in range(NUM_RECORDS):

    timestamp = start_time + timedelta(hours=i)

    record = {
        "timestamp": timestamp,
        "resource_id": f"RES-{1000 + i}",
        "service": np.random.choice(services),
        "region": np.random.choice(regions),
        "cpu_percent": round(np.random.uniform(10, 95), 2),
        "memory_percent": round(np.random.uniform(20, 90), 2),
        "storage_gb": round(np.random.uniform(50, 1000), 2),
        "network_mb": round(np.random.uniform(10, 5000), 2),
        "requests": np.random.randint(100, 10000),
        "uptime_percent": round(np.random.uniform(95, 100), 2),
        "cost_inr": round(np.random.uniform(10, 500), 2)
    }

    data.append(record)

# Convert data into DataFrame
df = pd.DataFrame(data)

# Save CSV file
df.to_csv("data/cloud_infrastructure.csv", index=False)

print("Cloud infrastructure dataset generated successfully!")
print(f"Total records: {len(df)}")
print("\nFirst 5 records:")
print(df.head())