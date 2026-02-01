original = input("Enter a string: ")
reverse_text = ""
reversed_text = (original) -1
i = len(original) - 1
while i >= 0:
    reverse_text += original[i]
    i -= 1
print(f"Reversed string: {reverse_text}")   