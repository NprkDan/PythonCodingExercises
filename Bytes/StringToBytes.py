#string to bytes 
def string_to_bytes(input_string):
    input_string = "test string "
    bytes_data = input_string.encode('utf-8')
    if isinstance(bytes_data, bytes):
        print(bytes_data)
    return bytes_data

string_to_bytes("test string ")