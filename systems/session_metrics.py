# systems/session_metrics.py

import csv
from pathlib import Path
from datetime import datetime

class SessionMetrics:

    def __init__(self):

        self.start_time = None

        self.csv_file = Path(
            "session_log.csv"
        )

    def begin(self):

        self.start_time = datetime.now()

    def save_session(
        self,
        level,
        coins
    ):

        if self.start_time is None:
            return

        duration = (
            datetime.now() -
            self.start_time
        ).total_seconds()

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
                    "duration",
                    "level",
                    "coins"
                ])

            writer.writerow([
                datetime.now(),
                round(duration, 2),
                level,
                coins
            ])

