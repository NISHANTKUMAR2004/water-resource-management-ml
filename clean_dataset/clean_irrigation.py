import pandas as pd
import numpy as np

# Load irrigation dataset
df = pd.read_csv("irrigation.csv")

print("Loaded Columns:\n", df.columns)

# Strip whitespace and standardize column names
df.columns = df.columns.str.strip()

# Standardize text columns
df["State Name"] = df["State Name"].astype(str).str.strip().str.upper()
df["Dist Name"] = df["Dist Name"].astype(str).str.strip().str.upper()

# Replace -1 and other invalid values with NaN
df = df.replace(-1, np.nan)

# Identify numeric columns
text_cols = ["Dist Code", "State Code", "State Name", "Dist Name", "Year"]
numeric_cols = [col for col in df.columns if col not in text_cols]

# Convert numeric columns to float
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

# Fill missing values using mean of each column
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Save final cleaned file
df.to_csv("irrigated_clean.csv", index=False)

print("\nIrrigation dataset cleaned successfully!")
