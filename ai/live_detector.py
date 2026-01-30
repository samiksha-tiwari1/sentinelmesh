"""
Live AI Anomaly Detector for SentinelMesh

This module is imported directly by the gateway.
It evaluates every incoming payload in real time.
"""

print(" LIVE_DETECTOR LOADED FROM:", __file__)

import numpy as np
from sklearn.ensemble import IsolationForest


# ---------------------------------------------------------
# Train baseline model ONCE when this file is imported
# ---------------------------------------------------------

def train_baseline_model():
    """
    Train AI on what NORMAL IoT traffic looks like.
    """

    normal_samples = []

    # Typical temperature readings (integers)
    for _ in range(300):
        value = np.random.randint(15, 40)
        normal_samples.append([1, len(str(value))])

    # Typical float readings
    for _ in range(200):
        value = np.random.uniform(10, 100)
        normal_samples.append([1, len(str(value))])

    # Small legitimate strings (metadata / states)
    for _ in range(150):
        normal_samples.append([0, np.random.randint(1, 12)])

    # Medium numeric lengths
    for _ in range(150):
        normal_samples.append([1, np.random.randint(2, 6)])

    model = IsolationForest(
        contamination=0.01,
        random_state=42
    )
    model.fit(normal_samples)

    return model


# Train model once
MODEL = train_baseline_model()


# ---------------------------------------------------------
# Feature extraction from payload
# ---------------------------------------------------------

print(" LIVE_DETECTOR FROM:", __file__)
def extract_features(payload: dict):
    print("RAW PAYLOAD IN AI:", payload)

    value = list(payload.values())[0]
    print("TYPE OF VALUE:", type(value))
    print("LENGTH:", len(str(value)))

    is_numeric = isinstance(value, (int, float))
    length = len(str(value))

    return np.array([[int(is_numeric), length]])


# ---------------------------------------------------------
# Public function used by gateway
# ---------------------------------------------------------

def is_anomalous(payload: dict) -> bool:
    value = list(payload.values())[0]

    # 🚨 Hard security guard (critical)
    if isinstance(value, str) and len(value) > 1000:
        print("🚨 RULE BLOCK: Huge string payload")
        return True

    features = extract_features(payload)
    prediction = MODEL.predict(features)

    return prediction[0] == -1