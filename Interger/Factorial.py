# looking for factorial number of a given number

number = int(input("Enter a number to compute its factorial: "))
factorial = 1

while number > 0:
    factorial = factorial * number
    number = number - 1
print(f"The factorial of input number is: {factorial}")
