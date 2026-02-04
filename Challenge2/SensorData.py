# Analyze mixed sensor data
sensor_data = [
    ("temp", 22.4), 
    ("pressure", 1013), 
    ("temp", 23.1), 
    ("humidity", 45.7),
    ("pressure", 1012)
]

readings = {"temp": [], "pressure": [], "humidity": []}
for data_type, value in sensor_data:
    if data_type in readings:
        readings[data_type].append(value)

results = {}
for data_type, values in readings.items():
    if values:
        results[data_type] = {
            "min": min(values),
            "max": max(values),
            "avg": sum(values)/len(values)
        }

print("Sensor Summary:")
for data_type, stats in results.items():
    print(f"{data_type.capitalize()}:")
    print(f"  Min: {stats['min']}, Max: {stats['max']}, Avg: {stats['avg']:.1f}")