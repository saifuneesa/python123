# 1 file handling

# used for reading,writing,updating,andmanaging files on a computer

# 2 file operation

# open:open()function to open a file
# Read:read(),readline(),readlines()for reading file contennt
# Write :write() and writeline() for writing data
# close: close()to close a file after operations

# 3  Opening and Closing Files 

# . Syntax: open(filename, mode) 
# o filename: Name or path of the file. 
# o mode: Determines the file access mode. 
# File Modes: 

# . 'r' – Read mode (default): Opens a file for reading. 
# .'w' – Write mode: Opens a file for writing (overwrites if exists). 
# . 'a' – Append mode: Opens a file for appending data. 
# .'r+' – Read and Write mode. 
# . 'w+' – Write and Read mode (overwrites if exists). 
# .'a+' – Append and Read mode. 

# file = open("sample2.txt", "r")       # Open file in read mode
# a =file.read()
# print(a)
# file.close()

# 4. Reading Files

# 1. read() Method 

#  Reads the entire content of the file as a single string. 

# file = open("sample2.txt", "r") 
# a = file.read() 
# print(a) 
# file.close()

# 2. readline() Method 

#  Reads one line at a time from the file. 
# file = open("sample2.txt", "r") 
# a = file.readline() 
# print(a) 
# file.close()

# 3. readlines() Method 

#  Reads all lines in a file and returns them as a list of strings. 
# file = open("sample2.txt", "r") 
# a = file.readlines() 
# print(a) 
# file.close()

# 5. Writing to Files 

# 1. write() Method 
#  Writes a single string to the file.

# file = open("sample3.txt", "w") 
# file.write("Hello, World!") 
# file.close()

# 2. writelines() Method 

#  Writes a list of strings to the file.
file = open("sample3.txt", "w") 
lines = ["Hello\n", "Welcome to Python file handling\n"] 
file.writelines(lines) 
file.close()

# 6. Appending Data 
# Using 'a' or 'a+' modes, you can add new content to the end of a file without overwriting its existing content.

# file = open("sample3.txt", "a") 
# file.write("Appended text.\n") 
# file.close()

# 7. Using with Statement

# with open("sample3.txt", "r") as file: 
#  content = file.read() 
# print(content) 

# 8. File Positioning (Seek and Tell) 

file = open("sample2.txt", "r") 
file.seek(5)                   # Move to 5th byte from the start 
print(file.read()) 
file.close()


# 9. Handling Exceptions in File Handling 


not compleat


