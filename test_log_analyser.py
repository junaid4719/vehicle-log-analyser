"""
Unit tests for the Vehicle Log Analyser.
Run with: pytest test_log_analyser.py
"""

import csv
import os
import pytest
from log_analyser import VehicleLogAnalyser


@pytest.fixture
def sample_log(tmp_path):
    """Creates a temporary CSV log file with known good and bad rows."""
    log_path = tmp_path / "test_log.csv"

    rows = [
        {
            "timestamp": "t1",
            "engine_temp_c": "90",
            "rpm": "2000",
            "speed_kph": "50",
            "battery_voltage": "12.6",
        },
        {
            "timestamp": "t2",
            "engine_temp_c": "120",
            "rpm": "2000",
            "speed_kph": "50",
            "battery_voltage": "12.6",
        },  # over temp
        {
            "timestamp": "t3",
            "engine_temp_c": "90",
            "rpm": "7000",
            "speed_kph": "50",
            "battery_voltage": "12.6",
        },  # over rpm
    ]

    with open(log_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    return str(log_path)


def test_default_thresholds_created(tmp_path, sample_log):
    thresholds_path = str(tmp_path / "thresholds.json")
    analyser = VehicleLogAnalyser(log_file=sample_log, thresholds_path=thresholds_path)
    assert os.path.exists(thresholds_path)


def test_detects_correct_number_of_faults(tmp_path, sample_log):
    thresholds_path = str(tmp_path / "thresholds.json")
    analyser = VehicleLogAnalyser(log_file=sample_log, thresholds_path=thresholds_path)
    analyser.analyse()
    assert len(analyser.faults) == 2  # temp fault + rpm fault


def test_no_faults_on_clean_data(tmp_path):
    log_path = tmp_path / "clean_log.csv"
    with open(log_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "engine_temp_c", "rpm"])
        writer.writeheader()
        writer.writerow({"timestamp": "t1", "engine_temp_c": "90", "rpm": "2000"})

    thresholds_path = str(tmp_path / "thresholds.json")
    analyser = VehicleLogAnalyser(
        log_file=str(log_path), thresholds_path=thresholds_path
    )
    analyser.analyse()
    assert len(analyser.faults) == 0


def test_missing_log_file_does_not_crash(tmp_path):
    fake_log = str(tmp_path / "missing.csv")
    thresholds_path = str(tmp_path / "thresholds.json")
    analyser = VehicleLogAnalyser(log_file=fake_log, thresholds_path=thresholds_path)
    analyser.analyse()  # should log an error, not raise


def test_report_is_generated(tmp_path, sample_log):
    thresholds_path = str(tmp_path / "thresholds.json")
    report_path = str(tmp_path / "report.txt")
    analyser = VehicleLogAnalyser(log_file=sample_log, thresholds_path=thresholds_path)
    analyser.analyse()
    analyser.generate_report(output_path=report_path)

    assert os.path.exists(report_path)
    with open(report_path) as f:
        content = f.read()
    assert "engine_temp_c" in content
