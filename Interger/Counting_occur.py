#Counting number occurrences from a list
numbers = [1, 2, 3, 4, 2, 5, 1, 2, 3, 4, 2, 2,2,5,6,7,8,2]
count = 0
target = int(input("Enter the number to count its occurrences between 1 and 8: "))
for num in numbers:
    if num == target:
        count += 1
print(f"The number {target} occurs {count} times in the list.")