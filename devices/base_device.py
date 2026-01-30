"""
BaseDevice

This is the abstract representation of an IoT device in SentinelMesh.

IMPORTANT (Phase 3 change):
- Device identity is NO LONGER randomly generated.
- Device must be started with a fixed DEVICE_ID (environment variable).
- This DEVICE_ID will later be tied to a cryptographic certificate.

This mirrors real IoT onboarding where every device has a permanent identity.
"""

import time
import os
from common.config import INGEST_ENDPOINT
from common.http_client import post_to_gateway


class BaseDevice:
    def __init__(self, device_type: str, interval: int):
        """
        :param device_type: Type of the device (sensor, actuator, camera)
        :param interval: How frequently device sends data
        """

        # ---- Phase 3: Enforce fixed device identity ----
        # Device MUST have a predefined identity.
        # This identity will later map to certificates and trust rules.
        self.device_id = os.getenv("DEVICE_ID")
        if not self.device_id:
            raise ValueError(
                "DEVICE_ID environment variable not set. "
                "Run device using: export DEVICE_ID=<device-name>"
            )

        self.device_type = device_type
        self.interval = interval
        self.gateway_url = INGEST_ENDPOINT

    def generate_payload(self) -> dict:
        """
        Each child device must implement how it generates data.
        """
        raise NotImplementedError

    def build_message(self, payload: dict) -> dict:
        """
        Construct the message sent to the gateway.

        NOTE:
        Later phases will modify this method to:
        - Add cryptographic signatures
        - Encrypt payload
        - Attach certificates
        """
        return {
            "gateway_url": self.gateway_url,
            "data": {
                "device_id": self.device_id,
                "device_type": self.device_type,
                "timestamp": time.time(),
                "payload": payload
            }
        }

    def send(self, payload: dict):
        """
        Send data to the gateway using the current transport layer (HTTP for now).
        This will later be replaced with MQTT over TLS without changing device logic.
        """
        message = self.build_message(payload)
        status = post_to_gateway(message)

        print(f"[{self.device_type} | {self.device_id}] -> {payload} | status={status}")

    def run(self):
        """
        Main device loop.
        Device continuously generates data and sends to gateway.
        """
        while True:
            payload = self.generate_payload()
            self.send(payload)
            time.sleep(self.interval)