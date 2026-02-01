#Sum of N natural numbers

n = int(input("Enter a positive integer: "))
total = 0
for integer in range(1, n + 1):
    total += integer
print("Sum of numbers from 1 to", n, "is:", total)
