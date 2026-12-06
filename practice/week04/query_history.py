# Week 4 - Project 4
# AskData query history management

import json
from datetime import datetime

HISTORY_FILE = "query_history.json"


def load_history():
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Error: Query history file is corrupted.")
        raise


def save_query(query, status, message):
    history = load_history()

    record = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "query": query,
        "status": status,
        "message": message
    }

    history.append(record)

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)
