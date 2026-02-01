#        c0unting vowels in a string

vowels = "aeiouAEIOU"
vowel_count = 0
text = input("Enter a string: ")
print("Counting vowels in the string...")
for characters in text:
    if characters in vowels:
        vowel_count += 1
print(f"Total number of vowels: {vowel_count}") 