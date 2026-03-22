import pandas as pd
import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "user_funnel_data.csv"

np.random.seed(42)

n_users = 2000

signup_dates = pd.to_datetime(
    np.random.choice(
        pd.date_range("2025-01-01", "2025-03-31", freq="D"),
        size=n_users
    )
)

df = pd.DataFrame({
    "user_id": range(1, n_users + 1),
    "signup_date": signup_dates,
    "device": np.random.choice(["mobile", "desktop"], size=n_users, p=[0.6, 0.4]),
    "channel": np.random.choice(["organic", "paid", "referral"], size=n_users, p=[0.5, 0.3, 0.2]),
})

# Funnel steps
df["visited"] = 1
df["signed_up"] = np.random.binomial(1, 0.75, n_users)

# Activation depends on signup
activation_probs = np.where(df["device"] == "mobile", 0.55, 0.65)
df["activated"] = [
    np.random.binomial(1, p) if signed_up == 1 else 0
    for signed_up, p in zip(df["signed_up"], activation_probs)
]

# Purchase depends on activation
purchase_probs = np.where(df["channel"] == "paid", 0.18, 0.24)
df["purchased"] = [
    np.random.binomial(1, p) if activated == 1 else 0
    for activated, p in zip(df["activated"], purchase_probs)
]

# Retention flags
retention_day_1_probs = np.where(df["device"] == "mobile", 0.42, 0.48)
retention_day_7_probs = np.where(df["channel"] == "referral", 0.24, 0.18)
retention_day_30_probs = np.where(df["channel"] == "organic", 0.11, 0.08)

df["retained_day_1"] = [
    np.random.binomial(1, p) if signed_up == 1 else 0
    for signed_up, p in zip(df["signed_up"], retention_day_1_probs)
]

df["retained_day_7"] = [
    np.random.binomial(1, p) if signed_up == 1 else 0
    for signed_up, p in zip(df["signed_up"], retention_day_7_probs)
]

df["retained_day_30"] = [
    np.random.binomial(1, p) if signed_up == 1 else 0
    for signed_up, p in zip(df["signed_up"], retention_day_30_probs)
]

df.to_csv(DATA_PATH, index=False)

print(f"Dataset saved to: {DATA_PATH}")