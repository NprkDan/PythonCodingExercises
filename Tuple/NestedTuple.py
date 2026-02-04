# Access elements in nested tuple
nested = (1, 2, (3, 4))
if isinstance(nested[2], tuple):
    print("Nested element:", nested[2][0])
else:
    print("No nested tuple found.")