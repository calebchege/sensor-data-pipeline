# Sensor Data Pipeline 🌡️

A Python pipeline that simulates IoT sensor data collection, cleaning, analysis, and automated report generation.

## Project Structure
- `sensor_readings.py` — Generates simulated temperature and distance sensor data
- `clean_data.py` — Validates and removes corrupt readings
- `analyse.py` — Statistical analysis and matplotlib visualisation
- `pipeline.py` — Orchestrates the full pipeline and generates a report

## How to Run
```bash
pip install matplotlib
python pipeline.py
```

## Output
- `sensor_log.csv` — Raw sensor data
- `sensor_clean.csv` — Cleaned data
- `sensor_analysis.png` — Temperature and distance charts
- `report.txt` — Full pipeline summary report

## Skills Demonstrated
- File I/O and CSV handling
- Data cleaning and validation
- Data visualisation with matplotlib
- Modular Python design
- Pipeline automation
