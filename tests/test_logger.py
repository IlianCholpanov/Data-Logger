import csv
from sensor_data_logger.logger import DataLogger

def test_logger_writes_file(tmp_path):
    filename = tmp_path / "test_log.csv"
    logger = DataLogger(str(filename))

    data = {"timestamp": "2025-10-19 12:00:00", "sensor": "temp", "value": 25.5}
    logger.log(data)

    with open(filename) as f:
        reader = list(csv.DictReader(f))

    assert len(reader) == 1
    assert reader[0]["sensor"] == "temp"
    assert float(reader[0]["value"]) == 25.5