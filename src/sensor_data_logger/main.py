from sensor import Sensor
from logger import DataLogger
from analyzer import Analyzer
import time

temperature = Sensor("Temperature", 20, 30)
pressure = Sensor("Pressure", 900, 1200)
humidity = Sensor("Humidity", 30, 70)
sensors = [temperature, pressure, humidity]

logger = DataLogger("../data/sensor_data.csv")

for _ in range(10):
    for sensor in sensors:
        data = sensor.read()
        logger.log(data)
    time.sleep(1)


analyzer = Analyzer("../data/sensor_data.csv")
analyzer.summary()
analyzer.plot()