# Check if a string contains digits
data = "abc123"
for ch in data:
    if ch.isdigit():
        print("Contains digits.")
        break
else:
    print("No digits found.")