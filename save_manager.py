# save_manager.py

import json
from pathlib import Path


SAVE_FILE = Path("save_data.json")


class SaveManager:

    def __init__(self):

        self.default_data = {
            "highest_level": 1,
            "total_coins": 0,
            "sessions_completed": 0,
            "best_times": {}
        }

    def load(self):

        if not SAVE_FILE.exists():
            self.save(self.default_data)
            return self.default_data

        try:
            with open(SAVE_FILE, "r") as f:
                return json.load(f)

        except Exception:
            return self.default_data

    def save(self, data):

        with open(SAVE_FILE, "w") as f:
            json.dump(
                data,
                f,
                indent=4
            )