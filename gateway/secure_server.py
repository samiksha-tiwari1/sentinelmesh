"""
Secure Gateway — SentinelMesh

Implements:
- Mutual TLS
- Device identity enforcement
- Behavior monitoring
- AI anomaly detection
- Zero-Trust policy enforcement
- Forensic logging
"""

print("SECURE_SERVER FROM:", __file__)

import uvicorn
from fastapi import FastAPI, Request

# ---- Security Layers ----
import ai.live_detector as live_detector
from gateway.behavior_monitor import is_behavior_anomalous
from gateway.policy_engine import is_payload_allowed
from gateway.logger import log_event
from gateway.device_registry import is_known_device


app = FastAPI()


@app.post("/ingest")
async def ingest(request: Request):
    data = await request.json()

    print("\n[DEBUG RECEIVED]:", data)

    device_id = data.get("device_id")
    payload = data.get("payload")

    # ---------------- Identity Check ----------------
    if not is_known_device(device_id):
        print(f"[GATEWAY] REJECTED unknown device: {device_id}")
        log_event(data, "rejected")
        return {"status": "rejected"}

    # ---------------- Behavior Check ----------------
    if is_behavior_anomalous(device_id):
        print(f"[GATEWAY] BLOCKED by behavior monitor: {device_id}")
        log_event(data, "blocked_by_behavior")
        return {"status": "blocked by behavior"}

    # ---------------- AI Payload Check ----------------
    if live_detector.is_anomalous(payload):
        print(f"[GATEWAY] AI BLOCKED anomalous payload from {device_id}")
        log_event(data, "blocked_by_ai")
        return {"status": "blocked by AI"}

    # ---------------- Policy Enforcement ----------------
    if not is_payload_allowed(device_id, payload):
        print(f"[GATEWAY] POLICY VIOLATION by {device_id}: {payload}")
        log_event(data, "blocked_by_policy")
        return {"status": "blocked by policy"}

    # ---------------- Accept Legitimate Traffic ----------------
    print(f"[GATEWAY] Accepted {device_id} | {payload}")
    log_event(data, "accepted")
    return {"status": "accepted"}


def run():
    """
    Start uvicorn with SSL enforcing Mutual TLS.
    """
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,

        # ---- Server certificate ----
        ssl_certfile="security/ca/gateway.crt",
        ssl_keyfile="security/ca/gateway.key",

        # ---- Require client certificate ----
        ssl_ca_certs="security/ca/ca.crt",
        ssl_cert_reqs=2,
    )


if __name__ == "__main__":
    run()