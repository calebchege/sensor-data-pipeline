import csv
import os

def clean_data():
    input_file = "sensor_log.csv"
    output_file = "sensor_clean.csv"

    if not os.path.exists(input_file):
        print("❌ sensor_log.csv not found.")
        return

    total = 0
    clean = []
    corrupt = 0

    with open(input_file, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            try:
                if row["timestamp"] == "" or row["temperature"] == "" or row["distance"] == "":
                    raise ValueError("Missing value")

                timestamp = int(row["timestamp"])
                temp = float(row["temperature"])
                distance = int(row["distance"])

                if not (15.0 <= temp <= 45.0):
                    raise ValueError(f"Temperature out of range: {temp}")
                if not (2 <= distance <= 400):
                    raise ValueError(f"Distance out of range: {distance}")

                clean.append({
                    "timestamp": timestamp,
                    "temperature": temp,
                    "distance": distance
                })

            except ValueError as e:
                corrupt += 1
                print(f"⚠️  Corrupt row removed — {e}")

    with open(output_file, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "temperature", "distance"])
        writer.writeheader()
        writer.writerows(clean)

    print(f"\n✅ Clean data saved to {output_file}")

    # ── Now returns useful data for pipeline ──
    return {
        "total": total,
        "clean": len(clean),
        "corrupt": corrupt,
        "file": output_file
    }