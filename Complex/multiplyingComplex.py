# Subtract two complex numbers

x = complex(input('Enter first complex number (e.g., 5+3j): '))
y = complex(input('Enter second complex number (e.g., 4+3j): '))
difference = x - y
if difference.real > 0:
    print("Difference:", difference)
else:
    print("Negative or zero real part.")

 