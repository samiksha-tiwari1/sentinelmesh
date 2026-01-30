"""
AI Anomaly Detector — Phase 6

Reads gateway traffic logs and detects abnormal device behavior.

Idea:
Normal sensor -> small numeric payload
Malicious sensor -> very large string payload ("X"*5000)

We train IsolationForest to learn "normal" patterns and flag anomalies.
"""

import json
import numpy as np
from sklearn.ensemble import IsolationForest


LOG_FILE = "logs/traffic_log.jsonl"


# -------------------------------
# Feature Extraction
# -------------------------------
def extract_features(entry: dict) -> list:
    """
    Convert a log entry into numeric features for ML.

    We handle REAL log structure from gateway logger.
    """

    # Logs might be saved in different shapes
    if "payload" in entry:
        payload = entry["payload"]
    elif "data" in entry and "payload" in entry["data"]:
        payload = entry["data"]["payload"]
    else:
        # Unknown structure -> ignore
        return [0, 0]

    value = list(payload.values())[0]

    # Feature 1: Is value numeric?
    is_numeric = isinstance(value, (int, float))

    # Feature 2: Length of value
    length = len(str(value))

    return [int(is_numeric), length]


# -------------------------------
# Load Data from Logs
# -------------------------------
def load_data():
    features = []

    with open(LOG_FILE, "r") as f:
        for line in f:
            entry = json.loads(line)
            feat = extract_features(entry)
            features.append(feat)

    return np.array(features)


# -------------------------------
# Train + Detect
# -------------------------------
def detect_anomalies(X):
    model = IsolationForest(contamination=0.2, random_state=42)
    model.fit(X)

    preds = model.predict(X)

    print("\nDetection Results:\n")

    for i, (feat, pred) in enumerate(zip(X, preds)):
        status = "ANOMALY" if pred == -1 else "NORMAL"
        print(f"{status:8} -> is_numeric={feat[0]} length={feat[1]}")


# -------------------------------
# Main
# -------------------------------
def main():
    X = load_data()

    if len(X) == 0:
        print("No data found in logs.")
        return

    print(f"Training on {len(X)} samples")
    detect_anomalies(X)


if __name__ == "__main__":
    main()