from pathlib import Path

# To open files in Python, use the built-in open() function.
# The mode controls what you can do with the file:
# 'r' = read, 'w' = write  in existing file and create if it doesn't exist, 'a' = append, 'b' = binary
#r+ is for reading and writing, 'x' is for exclusive creation, 't' is for text mode (default), and 'b' is for binary mode.
#w+ is for writing and reading, 'a+' is for appending and reading, 'rb' is for reading in binary mode, 'wb' is for writing in binary mode, and 'ab' is for appending in binary mode.
test_file = Path(__file__).with_name('test.txt')

with open(test_file, 'r', encoding='utf-8') as myfile:
    print(myfile.read())  # read the entire file

with open(test_file, 'a', encoding='utf-8') as myfile:
    myfile.write("This is a new line.\n")  # append a new line to the file