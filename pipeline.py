import datetime
from sensor_readings import sensor_readings
from clean_data import clean_data
from analyse import analyse_data

def run_pipeline():
    print("🚀 Starting sensor data pipeline...\n")
    generated_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ── Step 1: Generate ──────────────────────────────
    print("── Step 1: Generating sensor data ──")
    raw = sensor_readings()

    # ── Step 2: Clean ─────────────────────────────────
    print("\n── Step 2: Cleaning data ──")
    cleaned = clean_data()

    # ── Step 3: Analyse ───────────────────────────────
    print("\n── Step 3: Analysing data ──")
    stats = analyse_data()

    # ── Step 4: Write Report ──────────────────────────
    border = "═" * 37
    report = f"""
{border}
   SENSOR DATA PIPELINE REPORT
{border}
Generated:  {generated_at}

RAW DATA
  Total readings generated: {raw['total']}
  Saved to: {raw['file']}

DATA CLEANING
  Total rows processed:     {cleaned['total']}
  Corrupt readings removed: {cleaned['corrupt']}
  Clean readings saved to:  {cleaned['file']}

ANALYSIS
  Temperature — Min: {stats['temp_min']} | Max: {stats['temp_max']} | Avg: {stats['temp_avg']}
  Distance    — Min: {stats['dist_min']} | Max: {stats['dist_max']} | Avg: {stats['dist_avg']}
  Readings above 35°C: {stats['above_35']}
  Readings below 50cm: {stats['below_50']}

Plot saved to: {stats['plot_file']}
{border}
PIPELINE COMPLETED SUCCESSFULLY ✅
{border}
"""
    print(report)

    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print("Report saved to report.txt")

run_pipeline()