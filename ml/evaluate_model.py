import pandas as pd
import pickle

df_raw = pd.read_csv("processed/full_with_raw_and_scaled.csv")

with open("models/water_cluster_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

features = pd.read_csv("processed/features_scaled.csv")

clusters = model.predict(features)
df_raw["CLUSTER"] = clusters

df_raw.to_csv("processed/final_with_clusters.csv", index=False)

print("Evaluation complete. File saved as processed/final_with_clusters.csv")
print(df_raw["CLUSTER"].value_counts())
