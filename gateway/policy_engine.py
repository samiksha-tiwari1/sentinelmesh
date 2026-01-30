"""
Policy Engine — Phase 5

Defines what each device type is allowed to do.

Zero-Trust principle:
Authenticated device still must obey behavior rules.
"""

# Device roles
DEVICE_ROLES = {
    "temp-sensor-01": "sensor",
    "smart-bulb-01": "actuator",
    "camera-01": "camera"
}

# What each role is allowed to send
ROLE_PERMISSIONS = {
    "sensor": ["temperature_c"],
    "actuator": ["state"],
    "camera": ["frame_size_kb", "motion_detected"]
}


def is_payload_allowed(device_id: str, payload: dict) -> bool:
    """
    Check whether device is allowed to send this payload.
    """

    role = DEVICE_ROLES.get(device_id)
    if not role:
        return False

    allowed_fields = ROLE_PERMISSIONS.get(role, [])

    # Ensure payload contains only allowed fields
    for key in payload.keys():
        if key not in allowed_fields:
            return False

    return True