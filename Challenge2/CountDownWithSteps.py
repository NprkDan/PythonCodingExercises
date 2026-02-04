# Count down with custom steps
start = 20
end = 0
step = -3
current = start

print("Countdown:")
while current > end:
    print(current)
    current += step
else:
    print("Ignition!")