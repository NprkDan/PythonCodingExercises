# Update value in dictionary
item = {"item": "book", "price": 10}
if "price" in item:
    item["price"] = 15
    print("Updated dictionary:", item)
else:
    print("Price key missing.")