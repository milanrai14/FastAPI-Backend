# Creates a new files using x mode. It raises FileExistError if the file already exists
file = open("files/students.txt", "x")

file.close()

print("File created successfully!")