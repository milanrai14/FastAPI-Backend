# Read mode
file = open("files/students.txt", "r")
file.close()

# Write mode
file = open("files/students.txt", "w")
file.close()

# Append mode
file = open("files/students.txt", "a")
file.close()

# Exclusive creation mode
# Creates a new file only if it does not exist.
file = open("files/new_student.txt", "x")
file.close()

print("File modes demonstrated!")