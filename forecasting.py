import pandas as pd
import os
from sklearn.linear_model import LinearRegression

# Load cleaned dataset
df = pd.read_csv("data/cleaned_infrastructure.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Aggregate hourly cost
hourly_cost = df.groupby("timestamp")["cost_inr"].sum().reset_index()

# Create time index
hourly_cost["time_index"] = range(len(hourly_cost))

# Prepare model
X = hourly_cost[["time_index"]]
y = hourly_cost["cost_inr"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Forecast next 24 hours
future_indices = pd.DataFrame({
    "time_index": range(len(hourly_cost), len(hourly_cost) + 24)
})

predictions = model.predict(future_indices)

# Generate future timestamps
future_timestamps = pd.date_range(
    start=hourly_cost["timestamp"].max() + pd.Timedelta(hours=1),
    periods=24,
    freq="h"
)

# Create forecast dataframe
forecast_df = pd.DataFrame({
    "timestamp": future_timestamps,
    "predicted_cost_inr": predictions
})

# Avoid negative predictions
forecast_df["predicted_cost_inr"] = forecast_df["predicted_cost_inr"].clip(lower=0)

# Create output folder
os.makedirs("outputs/forecasts", exist_ok=True)

# Save forecast
forecast_df.to_csv(
    "outputs/forecasts/cost_forecast.csv",
    index=False
)

# Display results
print("=" * 45)
print("CLOUD COST FORECASTING")
print("=" * 45)

print("Historical hourly records:", len(hourly_cost))
print("Forecast period: Next 24 hours")
print("Predicted total cost (24 hours): ₹", round(forecast_df["predicted_cost_inr"].sum(), 2))

print("\nNext 5 forecast records:")
print(forecast_df.head())

print("\nForecasting completed successfully!")
print("Results saved in outputs/forecasts/cost_forecast.csv")