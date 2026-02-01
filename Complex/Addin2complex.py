
# Add two complex numbers
a = float(input('Enter imaginary part for first complex number: ')) * 1j
b = float(input('Enter real part for second complex number: ')) + 4j

sum_complex = a + b
if sum_complex.imag > 0:
    print("Sum:", sum_complex)
else:
    print("No imaginary part.")