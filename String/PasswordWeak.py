#check if password is weak
# Check if password is weak
password = input("Enter your password: ")


weak_passwords = ["123456", "654321", "111111", "000000", "ADMIN", "password",]

if len(password) < 6:
    print("Your password is weak (too short).")
elif password in weak_passwords:
    print("Your password is weak 1common password).")
else:
    print("Your password strength is okay.")