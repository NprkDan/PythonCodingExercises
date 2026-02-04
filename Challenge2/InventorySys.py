# Track and update product inventory
inventory = {"A001": 10, "B205": 5, "C077": 20}
sales = [("A001", 3), ("B205", 4), ("A001", 2)]

for item, qty in sales:
    if qty <= inventory.get(item, 0):
        inventory[item] -= qty
        print(f"Sold {qty} of {item}")
    else:
        print(f"Not enough {item} in stock")

print("\nRemaining inventory:")
for item, stock in inventory.items():
    print(f"{item}: {stock}")