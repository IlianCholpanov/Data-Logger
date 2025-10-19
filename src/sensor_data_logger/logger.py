import csv
import os

class DataLogger:
    def __init__(self, filename):
        self.filename = filename

        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["timestamp", "sensor", "value"])
                writer.writeheader()

    def log(self, data):
        with open(self.filename, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["timestamp", "sensor", "value"])
            writer.writerow(data)
