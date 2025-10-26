import os
import json
from .task import Task

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "tasks.json")
os.makedirs(DATA_DIR, exist_ok=True)

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return []
            data = json.loads(content)
            return [Task(**item) for item in data]
    except json.JSONDecodeError:
        print("Warning: Corrupted tasks.json — starting fresh.")
        return []

def save_tasks(tasks):
    with open(DATA_FILE, "w") as file:
        json.dump([task.__dict__ for task in tasks], file, indent=4)