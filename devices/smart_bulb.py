import random
from devices.base_device import BaseDevice


class SmartBulb(BaseDevice):
    def __init__(self):
        super().__init__(device_type="smart_bulb", interval=7)

    def generate_payload(self):
        return {
            "state": random.choice(["ON", "OFF"])
        }