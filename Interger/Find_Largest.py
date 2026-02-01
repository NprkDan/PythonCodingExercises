#Find the largest number from a list
numbers = [12, 45, 7, 23, 99, 54] 
largest = numbers[0]
for number in numbers:
    if number > largest:
        largest = number
print("The largest number is:", largest)
