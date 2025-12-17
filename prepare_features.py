import pandas as pd
from sklearn.preprocessing import StandardScaler
import numpy as np
import os

print("\n🔍 Loading merged dataset...")

df = pd.read_csv("clean_dataset/merged_dataset.csv")

# ----------------------------------------------------
# 1. DEFINE FEATURE LIST
# ----------------------------------------------------
features = [
    "ANNUAL", "JAN-FEB", "MAR-MAY", "JUN-SEP", "OCT-DEC",

    "BWEL_M", "BWEL_PMR", "DWEL_M", "TWEL_M",

    "JUNE", "JULY", "AUG_RUN", "SEPT",

    "JUNE_WIND", "JULY_WIND", "AUG_WIND",

    "RICE IRRIGATED AREA (1000 ha)",
    "WHEAT IRRIGATED AREA (1000 ha)",
    "PULSES IRRIGATED AREA (1000 ha)",
    "SUGARCANE IRRIGATED AREA (1000 ha)",
    "COTTON IRRIGATED AREA (1000 ha)"
]

print("\n📌 Selected features:")
for f in features:
    print(" -", f)

# ----------------------------------------------------
# 2. CHECK MISSING COLUMNS
# ----------------------------------------------------
missing_cols = [col for col in features if col not in df.columns]

if missing_cols:
    print("\n❌ ERROR — These required columns are missing:")
    print(missing_cols)
    print("\nFix dataset before proceeding.")
    exit()
else:
    print("\n✅ All required columns are available.\n")


# ----------------------------------------------------
# 3. Extract feature data
# ----------------------------------------------------
X = df[features].copy()

print("📌 Shape before cleaning:", X.shape)

# ----------------------------------------------------
# 4. Handle missing values
# ----------------------------------------------------
# Fill NaN with column median (best for skewed environmental data)
X = X.fillna(X.median())

print("📉 Missing values filled with median.")

# ----------------------------------------------------
# 5. Scale features
# ----------------------------------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_scaled_df = pd.DataFrame(X_scaled, columns=features)

# ----------------------------------------------------
# 6. Save processed dataset
# ----------------------------------------------------
os.makedirs("processed", exist_ok=True)

X_scaled_df.to_csv("processed/features_scaled.csv", index=False)
df.to_csv("processed/full_with_raw_and_scaled.csv", index=False)

print("\n====================================")
print("🎉 PREPROCESSING COMPLETED SUCCESSFULLY!")
print("📂 Scaled features saved to: processed/features_scaled.csv")
print("📂 Full dataset saved to: processed/full_with_raw_and_scaled.csv")
print("====================================\n")
