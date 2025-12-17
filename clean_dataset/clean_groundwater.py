import pandas as pd
import numpy as np

# Load Excel using the correct header row (row index 8)
df = pd.read_excel("groundwater.xlsx", header=8)

# Strip column names of extra spaces
df.columns = df.columns.str.strip()

# Print to check
print("Loaded columns:\n", df.columns)

# Replace the "." values with NaN
df = df.replace(".", np.nan)

# Identify numeric columns automatically
numeric_cols = df.columns.drop(["STNAME", "DTNAME", "STCODE", "DIST"])  # safe

# Convert to numeric
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

# Clean text columns
df["DTNAME"] = df["DTNAME"].astype(str).str.strip().str.upper()
df["STNAME"] = df["STNAME"].astype(str).str.strip().str.upper()

# Fill missing numeric values with column mean
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Save cleaned file
df.to_csv("groundwater_clean.csv", index=False)

print("\nGroundwater dataset cleaned successfully!")
