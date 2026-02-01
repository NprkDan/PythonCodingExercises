#CValculate BMI (Body Mass Index)
weight = float(input("Enter weight in kilograms: "))
height = float(input("Enter height in meters: "))
bmi = weight / (height ** 2)
print(f'you BMI is: {bmi:.2f}')
if bmi > 25:
    print("You are overweight.")
elif bmi > 18.5:
    print("You have a normal weight.")
else:
    print("You are underweight.")