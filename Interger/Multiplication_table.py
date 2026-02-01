#Multiplication table of a given number

number = int(input("Entry a number to display its multiplication table: "))
for numbers in range(1, 11):
    Math = number * numbers
    print(f"{number} x {numbers} = {Math}")