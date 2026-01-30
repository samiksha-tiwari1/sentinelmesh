"""
Gateway Server — Phase 3 (Identity Enforcement)

This server is the Zero-Trust choke point.

New rule introduced in Phase 3:
The gateway will ONLY accept data from known, registered devices.
"""
print("=== NEW GATEWAY CODE LOADED ===")
from fastapi import FastAPI, Request
from gateway.logger import log_event
from gateway.device_registry import is_known_device

app = FastAPI()


@app.post("/ingest")
async def ingest(request: Request):
    """
    All device traffic enters here.

    Phase 3 logic:
    - Extract device_id
    - Check if device is registered
    - Reject unknown devices
    """

    data = await request.json()

    device_id = data.get("device_id")
    payload = data.get("payload")

    # ---- Identity Check ----
    if not is_known_device(device_id):
        print(f"[GATEWAY] REJECTED unknown device: {device_id}")
        return {"status": "rejected", "reason": "unknown device"}

    # ---- Log only trusted device data ----
    log_event(data)

    print(f"[GATEWAY] Accepted {device_id} | {payload}")
    return {"status": "accepted"}