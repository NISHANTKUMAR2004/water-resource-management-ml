import pickle
import numpy as np
import os

# ✅ ml/ directory ka path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ✅ models folder ml ke andar hai
MODEL_PATH = os.path.join(BASE_DIR, "models", "water_cluster_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(SCALER_PATH, "rb") as f:
    scaler = pickle.load(f)


def predict_cluster(user_input: dict):
    """
    7 user inputs → internally mapped to 21 features
    """

    annual = float(user_input["annual"])
    groundwater = float(user_input["groundwater"])
    rice = float(user_input["rice"])
    wheat = float(user_input["wheat"])
    windspeed = float(user_input["windspeed"])
    sugarcane = float(user_input["sugarcane"])
    dugwell_count = float(user_input["dugwell_count"])

    # -------- 7 → 21 FEATURE EXPANSION -------- #
    features_21 = [
        annual,                    # ANNUAL
        annual * 0.15,             # JAN-FEB
        annual * 0.25,             # MAR-MAY
        annual * 0.45,             # JUN-SEP
        annual * 0.15,             # OCT-DEC

        groundwater,               # BWEL_M
        groundwater * 1.05,        # BWEL_PMR
        dugwell_count * 0.8,       # DWEL_M
        groundwater * 1.2,         # TWEL_M

        annual * 0.10,             # JUNE
        annual * 0.15,             # JULY
        annual * 0.12,             # AUG_RUN
        annual * 0.08,             # SEPT

        windspeed * 0.9,           # JUNE_WIND
        windspeed * 1.0,           # JULY_WIND
        windspeed * 1.1,           # AUG_WIND

        rice,                      # RICE IRR
        wheat,                     # WHEAT IRR
        (rice + wheat) * 0.3,      # PULSES IRR (proxy)
        sugarcane,                 # SUGARCANE IRR
        (rice + sugarcane) * 0.2   # COTTON IRR (proxy)
    ]

    X = np.array(features_21).reshape(1, -1)
    X_scaled = scaler.transform(X)

    cluster = model.predict(X_scaled)[0]
    return int(cluster)
