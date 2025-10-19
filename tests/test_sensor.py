import pytest
from sensor_data_logger.sensor import Sensor

def test_sensor_read():
    sensor = Sensor("temp", 10, 20)
    data = sensor.read()

    assert "sensor" in data
    assert "value" in data
    assert "timestamp" in data
    assert data["sensor"] == "temp"
    assert 10 <= data["value"] <= 20