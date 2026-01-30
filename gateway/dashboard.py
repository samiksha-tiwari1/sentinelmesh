from fastapi import FastAPI
import json
import os

app = FastAPI()

LOG_FILE = "logs/traffic_log.jsonl"


def analyze_logs():
    stats = {
        "accepted": 0,
        "ai_blocked": 0,
        "policy_blocked": 0,
        "rejected": 0,
    }

    if not os.path.exists(LOG_FILE):
        return stats

    with open(LOG_FILE, "r") as f:
        for line in f:
            entry = json.loads(line)

            status = entry.get("status", "")

            if status == "accepted":
                stats["accepted"] += 1
            elif status == "blocked by AI":
                stats["ai_blocked"] += 1
            elif status == "blocked by policy":
                stats["policy_blocked"] += 1
            elif status == "rejected":
                stats["rejected"] += 1

    return stats


@app.get("/")
def dashboard():
    stats = analyze_logs()

    return f"""
    <html>
        <head>
            <title>SentinelMesh Live Dashboard</title>
            <meta http-equiv="refresh" content="2">
        </head>
        <body style="font-family: Arial; background:#111; color:#0f0; padding:40px;">
            <h1>🛡 SentinelMesh Live Traffic Dashboard</h1>
            <h2>Accepted: {stats['accepted']}</h2>
            <h2>AI Blocked: {stats['ai_blocked']}</h2>
            <h2>Policy Blocked: {stats['policy_blocked']}</h2>
            <h2>Unknown Device Rejected: {stats['rejected']}</h2>
        </body>
    </html>
    """