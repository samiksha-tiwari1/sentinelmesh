import sys

from devices.temp_sensor import TempSensor
from devices.smart_bulb import SmartBulb
from devices.camera import Camera


DEVICES = {
    "temp_sensor": TempSensor,
    "smart_bulb": SmartBulb,
    "camera": Camera
}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in DEVICES:
        print("Usage: python run_device.py [temp_sensor|smart_bulb|camera]")
        sys.exit(1)

    device = DEVICES[sys.argv[1]]()
    device.run()