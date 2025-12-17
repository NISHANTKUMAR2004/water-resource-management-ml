import pandas as pd
import numpy as np

# Load using correct header row (row index 8)
df = pd.read_excel("windspeed.xlsx", header=8)

# Clean column names
df.columns = df.columns.str.strip()

print("\nLoaded columns:\n", df.columns)

# Replace dot values with NaN
df = df.replace(".", np.nan)

# Standardize text columns
df["DISTNAME"] = df["DISTNAME"].astype(str).str.strip().str.upper()
df["STNAME"] = df["STNAME"].astype(str).str.strip().str.upper()

# Identify numeric columns
text_cols = ["STCODE", "STNAME", "DIST", "DISTNAME", "YEAR"]
numeric_cols = [col for col in df.columns if col not in text_cols]

# Convert numeric columns to float
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

# Fill missing values with mean of the column
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# Save cleaned dataset
df.to_csv("windspeed_clean.csv", index=False)

print("\nWind Speed dataset cleaned successfully!")
