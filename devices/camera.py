import random
from devices.base_device import BaseDevice


class Camera(BaseDevice):
    def __init__(self):
        super().__init__(device_type="camera", interval=3)

    def generate_payload(self):
        return {
            "frame_size_kb": random.randint(200, 600),
            "motion_detected": random.choice([True, False])
        }