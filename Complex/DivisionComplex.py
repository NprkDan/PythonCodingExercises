# Divide complex numbers
a = complex(input('Enter first complex number (e.g., 5+3j): '))
b = complex(input('Enter second complex number (e.g., 2+1j): '))
result = a / b
if result.imag > 0:
    print("Division result:", result)
else:
    print("Imaginary part non-positive.")