#byte occurences count

b = input(b'Enter data:').encode('utf-8')
count = 0
for byte in b:
    if byte == ord('a'):  # ord('a') returns ASCII value of 'a'
        count += 1
        print(f'byte A occurences: {count}')