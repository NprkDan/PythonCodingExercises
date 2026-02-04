# Generate grid coordinates
rows = range(1, 4)
cols = range(1, 3)
grid = []

for r in rows:
    for c in cols:
        grid.append((r, c))

print("2x3 Grid Coordinates:")
print(grid)