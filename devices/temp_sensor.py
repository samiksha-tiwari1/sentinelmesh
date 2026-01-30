import random
from devices.base_device import BaseDevice


class TempSensor(BaseDevice):
    def __init__(self):
        super().__init__(device_type="temp_sensor", interval=5)

    def generate_payload(self):
    # Compromised behavior: sensor pretending to be an actuator
      return {"temperature_c": "X"*5000}
  