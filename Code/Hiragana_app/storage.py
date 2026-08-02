import json
import os
import time

MISTAKE_FILE = "mistakes.json"
READING_FILE = "reading_history.json"


# -------------------------
#  Mistakes
# -------------------------
def load_mistakes():
    if os.path.exists(MISTAKE_FILE):
        with open(MISTAKE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_mistake(kana):
    data = load_mistakes()
    data[kana] = data.get(kana, 0) + 1
    with open(MISTAKE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)



# -------------------------
#  Reading practice history
# -------------------------
def load_reading_history():
    if os.path.exists(READING_FILE):
        with open(READING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_reading_session(session_data):
    """
    session_data: [
        {"kana": "あ", "time": 1.2},
        {"kana": "い", "time": 0.8},
        ...
    ]
    """
    history = load_reading_history()
    history.append({
        "timestamp": int(time.time()),
        "records": session_data
    })
    with open(READING_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
