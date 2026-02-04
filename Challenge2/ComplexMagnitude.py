# Find complex numbers with magnitude > 5
values = [3+2j, 6+8j, 1+1j, 4+3j, 5+0j]
threshold = 5
count = 0

for val in values:
    magnitude = (val.real**2 + val.imag**2)**0.5
    if magnitude > threshold:
        count += 1
        print(f"{val} has magnitude {magnitude:.2f} (>5)")

print(f"{count} numbers exceed magnitude 5")