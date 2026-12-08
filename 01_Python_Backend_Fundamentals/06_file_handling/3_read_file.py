# Reads the entire content of a file using read()

file = open("files/students.txt", "r")

content = file.read()

print(content)

file.close()