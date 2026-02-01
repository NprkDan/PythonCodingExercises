#ATM WIthrawal simulation


balance = 1000

user_input = input("Would you like to check your balance? (yes/no): ")
if user_input == "yes":
    print(f"Your current balance is: {balance}")
withdraw_amount = int(input("How much would you like to withdraw? "))
if withdraw_amount > balance:
    print("No funds available")
else:
    balance -= withdraw_amount
    print(f"your new balance is: {balance}")