

# Check if byte value exists
data = input(b'Enter bytes data: ').encode('utf-8')
if 112 in data:  # ASCII for 'p'
    print("Byte found.")
else:
    print("Byte not found.")