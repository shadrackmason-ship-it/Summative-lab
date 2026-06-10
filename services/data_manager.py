import json
import os
from models.user import User

DATA_FILE = "data/database.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        return [User.from_dict(u) for u in json.load(f)]

def save_data(users):
    os.makedirs("data", exist_ok=True)

    with open(DATA_FILE, "w") as f:
        json.dump([u.to_dict() for u in users], f, indent=4)