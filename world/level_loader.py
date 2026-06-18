# world/level_loader.py

import json
from pathlib import Path

from settings import LEVEL_DIR


class LevelLoader:

    def __init__(self):
        self.current_level = 1

    def load(self, level_number):

        level_file = LEVEL_DIR / f"level{level_number}.json"

        if not level_file.exists():
            raise FileNotFoundError(
                f"Missing level file: {level_file}"
            )

        with open(level_file, "r") as f:
            data = json.load(f)

        return data

    def parse_map(self, level_data):

        grid = level_data["map"]

        walls = []
        coins = []

        player_spawn = None
        exit_pos = None

        for row_index, row in enumerate(grid):

            for col_index, cell in enumerate(row):

                if cell == "#":
                    walls.append((col_index, row_index))

                elif cell == ".":
                    coins.append((col_index, row_index))

                elif cell == "P":
                    player_spawn = (
                        col_index,
                        row_index
                    )

                elif cell == "E":
                    exit_pos = (
                        col_index,
                        row_index
                    )

        return {
            "walls": walls,
            "coins": coins,
            "player_spawn": player_spawn,
            "exit": exit_pos
        }