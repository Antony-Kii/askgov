
from pathlib import Path

import numpy as np
import pandas as pd

# Locate the dataset
base_dir = Path(__file__).resolve().parent
df = pd.read_csv(base_dir / "messy_tickets.csv")

original_count = len(df)

# Profile the raw data
print("=== Raw Data ===")
print(df)

print("\n=== Missing Values ===")
print(df.isna().sum())

print("\nDuplicate rows:", df.duplicated().sum())

# Remove exact duplicates
df = df.drop_duplicates().copy()

# Standardize department names
df["department"] = df["department"].str.strip().str.upper()

# Convert resolution hours to numeric values
df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

# Validate records
valid_departments = ["IT", "HR", "TRAINING"]

valid = (
    df["ticket_id"].notna()
    & ~df["ticket_id"].duplicated(keep=False)
    & df["department"].isin(valid_departments)
    & np.isfinite(df["resolution_hours"])
    & (df["resolution_hours"] >= 0)
)

rejected = df.loc[~valid].copy()
clean = df.loc[valid].copy()

print("\n=== Rejected Records ===")
print(rejected)

print("\n=== Clean Data ===")
print(clean)

print("\n=== Data Quality Summary ===")
print("Original records:", original_count)
print("Clean records:", len(clean))
print("Removed records:", original_count - len(clean))

# Save the cleaned dataset
clean.to_csv(base_dir / "tickets_clean.csv", index=False)

print("\nClean dataset saved successfully.")
