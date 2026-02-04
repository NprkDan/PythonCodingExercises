# Count word frequency in a sentence
sentence = "apple banana apple orange"
freq = {}
for word in sentence.split():
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1
else:
    print(freq)

 