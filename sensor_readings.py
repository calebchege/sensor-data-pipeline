import random
import csv
import os

def sensor_readings():
    data = []

    for i in range(1, 21):
        temp = round(random.uniform(15.0, 45.0), 2)
        distance = random.randint(2, 400)
        print(f"[t={i}s] Temp: {temp}°C | Distance: {distance}cm")
        data.append({
            "timestamp": i,
            "temperature": temp,
            "distance": distance
        })

    file_exists = os.path.exists("sensor_log.csv")
    with open("sensor_log.csv", "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "temperature", "distance"])
        if not file_exists:
            writer.writeheader()
        writer.writerows(data)

    print("\n✅ Raw data saved to sensor_log.csv")
    
    # ── Now returns useful data for pipeline ──
    return {"total": len(data), "file": "sensor_log.csv"}