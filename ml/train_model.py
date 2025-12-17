import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pickle
import os

# ------------------------------
# Load Processed Dataset
# ------------------------------
df = pd.read_csv("processed/features_scaled.csv")

print("Shape of training dataset:", df.shape)

# ------------------------------
# Scale Data Again (full scaler saved)
# ------------------------------
scaler = StandardScaler()
X = scaler.fit_transform(df)

# Save scaler
os.makedirs("models", exist_ok=True)
with open("models/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

# ------------------------------
# Train KMeans Model
# ------------------------------
kmeans = KMeans(n_clusters=2, random_state=42)
kmeans.fit(X)

# Save model
with open("models/water_cluster_model.pkl", "wb") as f:
    pickle.dump(kmeans, f)

print("🎉 MODEL TRAINING COMPLETE!")
print("➡ Saved model: models/water_cluster_model.pkl")
print("➡ Saved scaler: models/scaler.pkl")
