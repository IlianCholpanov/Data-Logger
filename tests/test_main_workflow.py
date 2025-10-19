import pytest
from unittest.mock import patch

from sensor_data_logger.sensor import Sensor
from sensor_data_logger.logger import DataLogger
from sensor_data_logger.analyzer import Analyzer
import pandas as pd
import matplotlib


matplotlib.use("Agg")

@pytest.fixture
def fake_logger(tmp_path):
    filename = tmp_path / "sensor_data.csv"
    logger = DataLogger(str(filename))
    return logger, filename
def test_main_workflow(fake_logger):
    logger, filename = fake_logger

    temperature = Sensor("Temperature", 20, 30)
    pressure = Sensor("Pressure", 10, 5000)
    humidity = Sensor("Humidity", 25, 80)
    sensors = [temperature, pressure, humidity]

    with patch("time.sleep", return_value=None):
        for _ in range(10):
            for sensor in sensors:
                logger.log(sensor.read())

    df = pd.read_csv(filename)
    assert set(df["sensor"].unique()) == {"Temperature", "Pressure", "Humidity"}
    assert len(df) == 30

    analyzer = Analyzer(filename)
    analyzer.summary()
    analyzer.plot(show = False)