# Merge two dictionaries manually
d1 = {"a": 1, "b": 2}
d2 = {"c": 3}
for key in d2:
    d1[key] = d2[key]
else:
    print("Merged dictionary:", d1)