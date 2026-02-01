#Skip numbers divisible by 3

for number in range(1, 11):
    if number % 3 == 0:
        continue
    print(number)
else:
    print("This numbers is not divisible by 3.")

