# Remove spaces from a string
text = " Hello World "
result = ""
i = 0
while i < len(text):
    if text[i] != " ":
        result += text[i]
    i += 1
else:
    print("String without spaces:", result)
