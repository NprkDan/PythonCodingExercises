#terating over bytes

b = input(b'Enter bytes data: ').encode('utf-8')
for byte in b:
    print(byte)
else:
    print("Iteration complete.")