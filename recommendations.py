import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("data/cleaned_infrastructure.csv")

recommendations = []

# Analyze individual resources
for _, row in df.iterrows():

    if row["cpu_percent"] < 20 and row["cost_inr"] > df["cost_inr"].median():
        recommendations.append({
            "resource_id": row["resource_id"],
            "service": row["service"],
            "region": row["region"],
            "recommendation": "Review resource downsizing due to low CPU utilization and relatively high cost."
        })

    elif row["cpu_percent"] > 85:
        recommendations.append({
            "resource_id": row["resource_id"],
            "service": row["service"],
            "region": row["region"],
            "recommendation": "Investigate high CPU utilization and consider scaling."
        })

    elif row["memory_percent"] > 85:
        recommendations.append({
            "resource_id": row["resource_id"],
            "service": row["service"],
            "region": row["region"],
            "recommendation": "Investigate high memory utilization."
        })

    elif row["uptime_percent"] < 95:
        recommendations.append({
            "resource_id": row["resource_id"],
            "service": row["service"],
            "region": row["region"],
            "recommendation": "Investigate low uptime and resource availability."
        })

# Convert to DataFrame
recommendation_df = pd.DataFrame(recommendations)

# Create output folder
os.makedirs("outputs/recommendations", exist_ok=True)

# Save recommendations
output_file = "outputs/recommendations/optimization_recommendations.csv"

recommendation_df.to_csv(output_file, index=False)

# Display results
print("=" * 50)
print("CLOUD RESOURCE OPTIMIZATION RECOMMENDATIONS")
print("=" * 50)

print("Total recommendations generated:", len(recommendation_df))

if not recommendation_df.empty:
    print("\nSample recommendations:")
    print(recommendation_df.head(10).to_string(index=False))
else:
    print("\nNo recommendations generated.")

print("\nRecommendations completed successfully!")
print("Results saved in:", output_file)