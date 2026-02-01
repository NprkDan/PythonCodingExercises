#bytes decoding 

user = input("Enter random words:")
bytes_data = user.encode('utf-8')
byte_numbers = list(bytes_data)
print(f'Byte values: {byte_numbers}')
print(f'Bytes data: {bytes_data}')
decoded = bytes_data.decode('utf-8')
print(f'Decoded string: {decoded}')