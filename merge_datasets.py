import pandas as pd

# ---------------------------
# 1. LOAD CLEAN DATASETS
# ---------------------------

ground = pd.read_csv("clean_dataset/groundwater_clean.csv")
runoff = pd.read_csv("clean_dataset/runoff_clean.csv")
wind = pd.read_csv("clean_dataset/windspeed_clean.csv")
irrig = pd.read_csv("clean_dataset/irrigated_clean.csv")
rain = pd.read_csv("clean_dataset/rainfall_clean.csv")

# ---------------------------
# 2. STANDARDIZE COLUMN NAMES
# ---------------------------

# Groundwater
ground = ground.rename(columns={
    "STNAME": "STATE",
    "DTNAME": "DISTRICT"
})
ground["STATE"] = ground["STATE"].str.upper().str.strip()
ground["DISTRICT"] = ground["DISTRICT"].str.upper().str.strip()

# Runoff
runoff = runoff.rename(columns={
    "STNAME": "STATE",
    "DISTNAME": "DISTRICT"
})
runoff["STATE"] = runoff["STATE"].str.upper().str.strip()
runoff["DISTRICT"] = runoff["DISTRICT"].str.upper().str.strip()

# Windspeed
wind = wind.rename(columns={
    "STNAME": "STATE",
    "DISTNAME": "DISTRICT"
})
wind["STATE"] = wind["STATE"].str.upper().str.strip()
wind["DISTRICT"] = wind["DISTRICT"].str.upper().str.strip()

# Irrigation
irrig = irrig.rename(columns={
    "State Name": "STATE",
    "Dist Name": "DISTRICT",
    "Year": "YEAR"
})
irrig["STATE"] = irrig["STATE"].str.upper().str.strip()
irrig["DISTRICT"] = irrig["DISTRICT"].str.upper().str.strip()

# Rainfall
rain = rain.rename(columns={"STATE_UT": "STATE"})
rain["STATE"] = rain["STATE"].str.upper().str.strip()
rain["DISTRICT"] = rain["DISTRICT"].str.upper().str.strip()

# --------------------------------------
# 3. CREATE BASE USING YEAR-BASED DATA
# --------------------------------------

base = ground[["STATE", "DISTRICT", "YEAR"]].copy()
base = base.drop_duplicates()

# --------------------------------------
# 4. MERGE RAINFALL FIRST (NO YEAR)
# --------------------------------------

df = base.merge(rain, on=["STATE", "DISTRICT"], how="left")

# --------------------------------------
# 5. MERGE OTHER YEAR-BASED DATASETS
# --------------------------------------

df = df.merge(runoff, on=["STATE", "DISTRICT", "YEAR"], how="left", suffixes=("", "_RUN"))
df = df.merge(wind, on=["STATE", "DISTRICT", "YEAR"], how="left", suffixes=("", "_WIND"))
df = df.merge(irrig, on=["STATE", "DISTRICT", "YEAR"], how="left", suffixes=("", "_IRRIG"))
df = df.merge(ground, on=["STATE", "DISTRICT", "YEAR"], how="left", suffixes=("", "_GW"))

# --------------------------------------
# 6. SAVE FILE
# --------------------------------------

df.to_csv("clean_dataset/merged_dataset.csv", index=False)

print("\n====================================")
print("🎉 FINAL MERGED DATASET CREATED SUCCESSFULLY!")
print("📂 clean_dataset/merged_dataset.csv")
print("📊 Shape:", df.shape)
print("====================================\n")
