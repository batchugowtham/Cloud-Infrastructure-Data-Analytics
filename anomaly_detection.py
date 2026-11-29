import pandas as pd
from sklearn.ensemble import IsolationForest
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned_infrastructure.csv")

# Select resource metrics
features = [
    "cpu_percent",
    "memory_percent",
    "storage_gb",
    "network_mb",
    "requests",
    "cost_inr"
]

X = df[features]

# Create anomaly detection model
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

# Train and predict
df["anomaly"] = model.fit_predict(X)

# Convert predictions
df["anomaly_status"] = df["anomaly"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Separate anomalies
anomalies = df[df["anomaly"] == -1].copy()

# Create output folder
os.makedirs("outputs/anomalies", exist_ok=True)

# Save results
df.to_csv(
    "outputs/anomalies/all_anomaly_results.csv",
    index=False
)

anomalies.to_csv(
    "outputs/anomalies/detected_anomalies.csv",
    index=False
)

# Display results
print("ANOMALY DETECTION RESULTS")
print("=" * 40)

print("Total records:", len(df))
print("Normal records:", len(df[df["anomaly"] == 1]))
print("Detected anomalies:", len(anomalies))

print("\nAnomaly detection completed successfully!")
print("Results saved in outputs/anomalies/")