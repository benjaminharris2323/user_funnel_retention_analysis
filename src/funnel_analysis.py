import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "user_funnel_data.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["signup_date"])

# ----------------------------
# Funnel analysis
# ----------------------------
funnel_counts = {
    "Visited": df["visited"].sum(),
    "Signed Up": df["signed_up"].sum(),
    "Activated": df["activated"].sum(),
    "Purchased": df["purchased"].sum(),
}

funnel_df = pd.DataFrame.from_dict(funnel_counts, orient="index", columns=["users"])
funnel_df["conversion_from_previous"] = funnel_df["users"] / funnel_df["users"].shift(1)
funnel_df.iloc[0, 1] = 1.0
funnel_df["conversion_from_previous"] = funnel_df["conversion_from_previous"].round(4)

print("\nFunnel Analysis:")
print(funnel_df)

# ----------------------------
# Funnel by device
# ----------------------------
device_funnel = df.groupby("device")[["visited", "signed_up", "activated", "purchased"]].sum()
print("\nFunnel by Device:")
print(device_funnel)

device_funnel_rates = device_funnel.div(device_funnel["visited"], axis=0).round(4)
print("\nFunnel Conversion Rates by Device:")
print(device_funnel_rates)

# ----------------------------
# Retention analysis
# ----------------------------
retention_summary = pd.DataFrame({
    "Day 1 Retention": [df["retained_day_1"].mean()],
    "Day 7 Retention": [df["retained_day_7"].mean()],
    "Day 30 Retention": [df["retained_day_30"].mean()]
}).round(4)

print("\nOverall Retention:")
print(retention_summary)

# ----------------------------
# Cohort analysis by signup month
# ----------------------------
df["signup_month"] = df["signup_date"].dt.to_period("M").astype(str)

cohort_retention = df.groupby("signup_month")[["retained_day_1", "retained_day_7", "retained_day_30"]].mean().round(4)
print("\nCohort Retention by Signup Month:")
print(cohort_retention)

# ----------------------------
# Retention by device
# ----------------------------
device_retention = df.groupby("device")[["retained_day_1", "retained_day_7", "retained_day_30"]].mean().round(4)
print("\nRetention by Device:")
print(device_retention)

# ----------------------------
# Retention by acquisition channel
# ----------------------------
channel_retention = df.groupby("channel")[["retained_day_1", "retained_day_7", "retained_day_30"]].mean().round(4)
print("\nRetention by Channel:")
print(channel_retention)