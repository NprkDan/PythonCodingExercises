# Check if number is purely real
z = complex(input('Enter a complex number (e.g., 5+3j): '))
if z.imag == 0:
    print("Number has no imaginary part.")
else:
    print("Has an imaginary part.")