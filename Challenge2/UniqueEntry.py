# Filter duplicate sensor readings
readings = [22.1, 22.5, 22.1, 23.0, 22.5, 22.1]
unique = set()
duplicates = set()

for value in readings:
    if value in unique:
        duplicates.add(value)
    else:
        unique.add(value)

print(f"Original: {len(readings)} readings")
print(f"Unique values: {unique}")
print(f"Duplicate values: {duplicates}")