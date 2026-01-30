"""
Behavior Monitor — detects abnormal device request patterns
"""

import time
from collections import defaultdict, deque

# Track recent timestamps per device
DEVICE_TRAFFIC = defaultdict(lambda: deque(maxlen=20))

# Rules
WINDOW_SECONDS = 10
MAX_REQUESTS = 5


def is_behavior_anomalous(device_id: str) -> bool:
    now = time.time()
    timestamps = DEVICE_TRAFFIC[device_id]

    # Add current request time
    timestamps.append(now)

    # Count requests in last WINDOW_SECONDS
    recent = [t for t in timestamps if now - t <= WINDOW_SECONDS]

    if len(recent) > MAX_REQUESTS:
        print(f"🚨 BEHAVIOR BLOCK: {device_id} spamming ({len(recent)} reqs in {WINDOW_SECONDS}s)")
        return True

    return False