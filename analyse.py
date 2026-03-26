import csv
import statistics
import matplotlib.pyplot as plt

def analyse_data():
    input_file = "sensor_clean.csv"

    timestamps, temperatures, distances = [], [], []

    with open(input_file, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            timestamps.append(int(row["timestamp"]))
            temperatures.append(float(row["temperature"]))
            distances.append(int(row["distance"]))

    temp_min  = min(temperatures)
    temp_max  = max(temperatures)
    temp_avg  = round(statistics.mean(temperatures), 2)
    dist_min  = min(distances)
    dist_max  = max(distances)
    dist_avg  = round(statistics.mean(distances), 2)
    above_35  = sum(1 for t in temperatures if t > 35)
    below_50  = sum(1 for d in distances if d < 50)

    print("📊 Sensor Data Analysis")
    print("─" * 33)
    print(f"  Temp  — Min: {temp_min} | Max: {temp_max} | Avg: {temp_avg}")
    print(f"  Dist  — Min: {dist_min} | Max: {dist_max} | Avg: {dist_avg}")
    print(f"  Above 35°C: {above_35} | Below 50cm: {below_50}")

    plt.figure(figsize=(10, 6))

    plt.subplot(2, 1, 1)
    plt.plot(timestamps, temperatures, color="red", linestyle="-", marker="o", label="Temperature")
    plt.title("Temperature over Time")
    plt.xlabel("Timestamp (s)")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.legend()

    plt.subplot(2, 1, 2)
    plt.plot(timestamps, distances, color="blue", linestyle="--", marker="x", label="Distance")
    plt.title("Distance over Time")
    plt.xlabel("Timestamp (s)")
    plt.ylabel("Distance (cm)")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.savefig("sensor_analysis.png")
    plt.show()

    # ── Now returns useful data for pipeline ──
    return {
        "temp_min": temp_min, "temp_max": temp_max, "temp_avg": temp_avg,
        "dist_min": dist_min, "dist_max": dist_max, "dist_avg": dist_avg,
        "above_35": above_35, "below_50": below_50,
        "plot_file": "sensor_analysis.png"
    }