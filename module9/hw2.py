# String example (Unicode text)
text = "Hello, world!"
print("String:", text)

# Convert string to bytes (UTF-8 encoding)
byte_data = text.encode('utf-8')
print("Bytes:", byte_data)

# Convert bytes back to string
decoded_text = byte_data.decode('utf-8')
print("Decoded String:", decoded_text)

# Bytes cannot be directly modified like a string
try:
    byte_data[0] = 72  # Error: bytes object is immutable
except TypeError as e:
    print("Error:", e)

# Byte representation of special characters
byte_example = b"hello\x20world"  # '\x20' is a space in ASCII
print("Bytes with special encoding:", byte_example)

# Working with raw binary files
with open("example.bin", "wb") as f:
    f.write(byte_data)  # Write bytes to a binary file
