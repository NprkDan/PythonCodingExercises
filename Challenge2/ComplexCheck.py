# Identify quadrant of complex numbers
numbers = [3+4j, -2+3j, -1-1j, 2-3j]

for num in numbers:
    real = num.real
    imag = num.imag
    print(f"Number: {num}")
    
    if real > 0 and imag > 0:
        print("Quadrant I")
    elif real < 0 and imag > 0:
        print("Quadrant II")
    elif real < 0 and imag < 0:
        print("Quadrant III")
    else:
        print("Quadrant IV")