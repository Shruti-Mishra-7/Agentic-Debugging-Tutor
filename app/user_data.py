import json
from pathlib import Path

USER_DATA_FILE = Path(__file__).resolve().parent / "user_data.json"

def save_user_name(user_name):
    with open(USER_DATA_FILE, "w") as file:
        json.dump({"name": user_name}, file)


def load_user_name():
    if USER_DATA_FILE.exists():
        with open(USER_DATA_FILE, "r") as file:
            data = json.load(file)
            return data["name"]

    return None