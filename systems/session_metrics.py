import csv
from pathlib import Path
from datetime import datetime

class SessionMetrics:

    def __init__(self):

        self.csv_file = Path(
            "session_log.csv"
        )

        self.start_time = None

        self.end_time = None

        self.distance_traveled = 0.0

        self.coins_collected = 0

        self.levels_completed = 0

        self.previous_position = None

    def begin(self):

        self.start_time = datetime.now()

        self.distance_traveled = 0.0

        self.coins_collected = 0

        self.levels_completed = 0

        self.previous_position = None

    def session_time(self):

        if self.start_time is None:
            return 0

        return (
            datetime.now() -
            self.start_time
        ).total_seconds()

    def update_player_position(
        self,
        x,
        y
    ):

        if self.previous_position is None:

            self.previous_position = (
                x,
                y
            )

            return

        old_x, old_y = (
            self.previous_position
        )

        dx = x - old_x
        dy = y - old_y

        self.distance_traveled += (
            dx * dx +
            dy * dy
        ) ** 0.5

        self.previous_position = (
            x,
            y
        )

    def add_coin(self):

        self.coins_collected += 1

    def complete_level(self):

        self.levels_completed += 1

    def save_session(self):

        if self.start_time is None:
            return

        duration = self.session_time()

        file_exists = (
            self.csv_file.exists()
        )

        with open(
            self.csv_file,
            "a",
            newline=""
        ) as f:

            writer = csv.writer(f)

            if not file_exists:

                writer.writerow([
                    "timestamp",
                    "duration_seconds",
                    "coins_collected",
                    "levels_completed",
                    "distance_traveled"
                ])

            writer.writerow([
                datetime.now(),
                round(duration, 2),
                self.coins_collected,
                self.levels_completed,
                round(
                    self.distance_traveled,
                    2
                )
            ])

