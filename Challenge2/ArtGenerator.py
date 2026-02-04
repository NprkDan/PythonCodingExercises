# Create byte-based ASCII art
byte_values = [66, 65, 83, 73, 67]  # 'BASIC' in ASCII
art = b''
row = 1

while row <= 5:
    for byte_val in byte_values:
        char = bytes([byte_val])
        art += char * row + b' '
    art += b'\n'
    row += 1

print("ASCII Art:")
print(art.decode('utf-8'))