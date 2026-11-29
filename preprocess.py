import pandas as pd
import os

# Load the original dataset
input_file = "data/cloud_infrastructure.csv"

df = pd.read_csv(input_file)

print("Original Dataset Information")
print("-----------------------------")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# Convert timestamp into datetime format
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with missing values
df = df.dropna()

# Validate percentage columns
df = df[
    (df["cpu_percent"].between(0, 100)) &
    (df["memory_percent"].between(0, 100)) &
    (df["uptime_percent"].between(0, 100))
]

# Save cleaned dataset
output_file = "data/cleaned_infrastructure.csv"

df.to_csv(output_file, index=False)

print("\nData Cleaning Completed Successfully!")
print("Cleaned records:", len(df))
print("Cleaned dataset saved at:", output_file)