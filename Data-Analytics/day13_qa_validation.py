
import pandas as pd
from pathlib import Path

# Locate the project and source datasets
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "DataSets"

files = [
    DATA_DIR / "dubai_transactions_2026_part_1.csv",
    DATA_DIR / "dubai_transactions_2026_part_2.csv"
]

# Load and combine the original datasets
frames = [pd.read_csv(file) for file in files]
df = pd.concat(frames, ignore_index=True)

# Convert required columns
df["INSTANCE_DATE"] = pd.to_datetime(
    df["INSTANCE_DATE"], errors="coerce"
)
df["TRANS_VALUE"] = pd.to_numeric(
    df["TRANS_VALUE"], errors="coerce"
)

# Independent calculations
total_records = len(df)
total_value = df["TRANS_VALUE"].sum()
monthly_counts = (
    df.dropna(subset=["INSTANCE_DATE"])
      .groupby(df["INSTANCE_DATE"].dt.to_period("M"))
      .size()
)

print("\nDAY 13 – INDEPENDENT QA VALIDATION")
print("----------------------------------")
print(f"Total transaction records: {total_records}")
print(f"Total transaction value: {total_value:,.2f}")

for month in ["2026-01", "2026-02", "2026-10"]:
    count = monthly_counts.get(pd.Period(month, freq="M"), 0)
    print(f"{month} transaction count: {count}")

print("\nValidation calculations completed.")
print("Original CSV files were not modified.")
