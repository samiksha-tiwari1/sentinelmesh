"""
Device Registry

This file represents the list of devices that are officially
registered and allowed to communicate with the gateway.

In real zero-trust systems, this is a database of enrolled devices.
"""

KNOWN_DEVICES = {
    "temp-sensor-01",
    "smart-bulb-01",
    "camera-01"
}


def is_known_device(device_id: str) -> bool:
    return device_id in KNOWN_DEVICES