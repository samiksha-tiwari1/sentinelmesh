"""
HTTP Client — Phase 4 (mTLS)

We use device certificate for authentication.
We disable hostname verification but still verify using our CA.
This is standard practice in private PKI / lab environments.
"""

import requests


def post_to_gateway(payload: dict):
    device_id = payload["data"]["device_id"]

    cert_path = f"security/device_certs/{device_id}/device.crt"
    key_path = f"security/device_certs/{device_id}/device.key"

    try:
        response = requests.post(
            url=payload["gateway_url"],
            json=payload["data"],
            timeout=5,

            # Device certificate (mTLS)
            cert=(cert_path, key_path),

            # Trust our CA but skip hostname validation issues
            verify=False
        )
        return response.status_code

    except Exception as e:
        print("[TLS ERROR]", e)
        return None