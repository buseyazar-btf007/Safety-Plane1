import json
from datetime import datetime

STATE_FILE = "state.json"

def load():
    try:
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    except:
        return {"locked": False, "alerts": [], "log": []}

def save(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def log(state, msg):
    t = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    state["log"].append(f"{t} — {msg}")

def lock():
    state = load()
    state["locked"] = True
    log(state, "SYSTEM LOCKED")
    save(state)

def unlock():
    state = load()
    state["locked"] = False
    log(state, "SYSTEM UNLOCKED")
    save(state)

def emergency():
    state = load()
    state["alerts"].append("EMERGENCY")
    log(state, "EMERGENCY TRIGGERED")
    save(state)

def get_state():
    return load()
