# Remove all keys from dictionary
d = {"a": 1, "b": 2}
while d:
    key = list(d.keys())[0]
    del d[key]
else:
    print("All keys removed.", d)