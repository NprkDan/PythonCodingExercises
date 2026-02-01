# Calculate     the modulus (magnitude) of a complex number
z = complex(float(input('Enter real part: ')), float(input('Enter imaginary part: ')))
magnitude = (z.real**2 + z.imag**2)**0.5
if magnitude == 0:
    print("Magnitude:", magnitude)
else:
    print("Different magnitude.")