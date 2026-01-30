"""
Gateway Logger — Forensic traffic logging for SentinelMesh
Logs BOTH accepted and blocked traffic for AI + security analysis
"""

import json
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "traffic_log.jsonl")


def log_event(data: dict, status: str):
    os.makedirs(LOG_DIR, exist_ok=True)

    entry = {
        "device_id": data.get("device_id"),
        "device_type": data.get("device_type"),
        "timestamp": data.get("timestamp"),
        "payload": data.get("payload"),
        "status": status  # accepted | blocked_by_ai | blocked_by_policy | rejected
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")