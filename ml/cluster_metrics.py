import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
import pickle

# Load scaled dataset
df = pd.read_csv("processed/features_scaled.csv")

# Load model
with open("models/water_cluster_model.pkl", "rb") as f:
    model = pickle.load(f)

# Predict clusters
labels = model.predict(df)

# Compute metrics
silhouette = silhouette_score(df, labels)
dbi = davies_bouldin_score(df, labels)
ch_score = calinski_harabasz_score(df, labels)

print("=========================================")
print("📊 CLUSTER QUALITY METRICS")
print("=========================================")
print(f"✔ Silhouette Score: {silhouette:.4f} (Closer to 1 = better)")
print(f"✔ Davies–Bouldin Index: {dbi:.4f} (Lower = better)")
print(f"✔ Calinski–Harabasz Score: {ch_score:.4f} (Higher = better)")
print("=========================================")

