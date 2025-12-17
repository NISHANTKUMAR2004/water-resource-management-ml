import pandas as pd
import numpy as np

# Load the Excel file using the correct header row (row index 8)
df = pd.read_excel("runoff.xlsx", header=8)

# Clean column names
df.columns = df.columns.str.strip()

print("\nLoaded columns:\n", df.columns)

# Replace "." with NaN
df = df.replace(".", np.nan)

# Standardize district and state names
df["DISTNAME"] = df["DISTNAME"].astype(str).str.strip().str.upper()
df["STNAME"] = df["STNAME"].astype(str).str.strip().str.upper()

# Identify numeric columns
text_cols = ["STNAME", "DISTNAME", "STCODE", "DIST", "YEAR"]
numeric_cols = [col for col in df.columns if col not in text_cols]

# Convert numeric columns
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

# Fill missing numeric values with column mean
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Save cleaned dataset
df.to_csv("runoff_clean.csv", index=False)

print("\nRunoff dataset cleaned successfully!")
