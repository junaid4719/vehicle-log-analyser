# Vehicle Log Analyser

A Python tool that analyses vehicle diagnostic logs (CSV format), automatically detects sensor readings that fall outside safe operating thresholds, and generates a fault report. Inspired by automotive validation workflows, where large volumes of telemetry data need to be checked for anomalies quickly and reliably.

## Why this project

Modern vehicles generate huge volumes of sensor data (engine temperature, RPM, speed, battery voltage, and more). Manually reviewing this data for faults doesn't scale. This tool automates fault detection using configurable thresholds, and produces a clear report that could feed into a wider validation or CI pipeline.

## Features

- **Configurable thresholds** — safe operating ranges for each sensor are defined in `thresholds.json`, not hardcoded
- **CSV log parsing** — reads standard vehicle telemetry log format
- **Automated fault detection** — flags any row where a value falls outside its expected range
- **Report generation** — produces a readable `fault_report.txt` summarising every fault found, with row number and timestamp
- **Logging** — every fault and error is recorded with a timestamp in `log_analyser.log`
- **Unit tested** — covered by a `pytest` suite (see `test_log_analyser.py`)

## How it works

```
Read CSV log file
        ↓
For each row, check each sensor value
        ↓
Compare against thresholds.json
        ↓
Flag any value outside safe range
        ↓
Log the fault
        ↓
Generate fault_report.txt
```

## Requirements

- Python 3.10+
- `pytest` (for running tests)

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/vehicle-log-analyser.git
cd vehicle-log-analyser
pip install pytest
```

## Usage

1. Place your vehicle log CSV in the project folder (a `sample_vehicle_log.csv` is included to try it out).
2. Run:
   ```bash
   python log_analyser.py
   ```
3. On first run, a default `thresholds.json` is created automatically. Edit it to set your own safe ranges, e.g.:
   ```json
   {
       "engine_temp_c": {"min": 0, "max": 110},
       "rpm": {"min": 0, "max": 6500}
   }
   ```
4. Check `fault_report.txt` for the results and `log_analyser.log` for a full run history.

## Running the tests

```bash
pytest test_log_analyser.py -v
```

## Project structure

```
vehicle-log-analyser/
├── log_analyser.py            # Main analysis logic
├── test_log_analyser.py       # Unit tests
├── sample_vehicle_log.csv     # Example log file to test against
├── thresholds.json            # Auto-generated safe ranges (created on first run)
├── log_analyser.log           # Auto-generated run log (created on first run)
├── fault_report.txt           # Auto-generated report (created on first run)
├── .github/workflows/ci.yml   # CI pipeline: runs tests on every push
└── README.md
```

## Possible future improvements

- Support streaming/real-time log input instead of static CSV files
- Add severity levels to faults (warning vs critical)
- Export report as PDF or HTML alongside plain text
- Add traceability linking each fault back to a specific requirement ID

## License

MIT
