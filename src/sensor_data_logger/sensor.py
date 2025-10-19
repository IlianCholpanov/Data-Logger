import random
from datetime import datetime

class Sensor:
    def __init__(self, name, min_value, max_value):
        self.name = name
        self.min_value = min_value
        self.max_value = max_value

    def read(self):
        value = round(random.uniform(self.min_value, self.max_value), 2)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return {"sensor": self.name, "value": value, "timestamp": timestamp}
