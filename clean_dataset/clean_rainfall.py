import pandas as pd
import numpy as np

# ---- Step 1: Load CSV (auto-detect header row) ----
df = pd.read_csv("rainfall.csv", header=None)

# detect header row containing "JAN"
header_row = df[df.apply(lambda r: "JAN" in r.values, axis=1)].index[0]

# reload with header row
df = pd.read_csv("rainfall.csv", header=header_row)

print("Loaded Columns:")
print(df.columns)

# ---- Step 2: Clean column names ----
df.columns = df.columns.str.strip().str.upper().str.replace(" ", "_")

# ---- Step 3: Standardize district & state column names ----
# Renaming STATE_UT_NAME → STATE_UT
df = df.rename(columns={"STATE_UT_NAME": "STATE_UT"})

df["DISTRICT"] = df["DISTRICT"].astype(str).str.strip().str.upper()
df["STATE_UT"] = df["STATE_UT"].astype(str).str.strip().str.upper()

# ---- Step 4: Replace invalid entries with NaN ----
df = df.replace(["..", "...", "-", "_", "NA", ""], np.nan)

# ---- Step 5: Convert rainfall columns to numeric ----
non_numeric_cols = ["STATE_UT", "DISTRICT"]
rain_cols = [col for col in df.columns if col not in non_numeric_cols]

df[rain_cols] = df[rain_cols].apply(pd.to_numeric, errors="coerce")

# ---- Step 6: Fill missing values using column mean ----
df[rain_cols] = df[rain_cols].fillna(df[rain_cols].mean())

# ---- Step 7: Save cleaned dataset ----
df.to_csv("rainfall_clean.csv", index=False)

print("\nRainfall dataset cleaned successfully!")
