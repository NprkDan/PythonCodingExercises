# Find key with highest value
scores = {"Alice": 85, "Bob": 92, "Charlie": 88}
highest = list(scores.keys())[0]
for name in scores:
    if scores[name] > scores[highest]:
        highest = name
else:
    print("Top scorer:", highest, "with", scores[highest])

 