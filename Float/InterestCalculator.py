#interest calculator

amount = float(input("Enter the amount lent: "))
rate = float(input("Enter the interest rate: "))
time = float(input("Enter the time period in years: "))


interest = (amount * rate * time) / 100


print(f"Interest earned: {interest:.2f}")