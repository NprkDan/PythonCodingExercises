
# Attempt to modify a tuple
colors = ("red", "blue", "green")
try_index = 1
if try_index < len(colors):
    print("Tuples are immutable. Cannot change:", colors[try_index])
else:
    print("Index out of range.")

