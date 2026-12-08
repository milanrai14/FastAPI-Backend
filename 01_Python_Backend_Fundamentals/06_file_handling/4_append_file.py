"""
Adds new data to the end of an existing file using a mode without removing existing content.
"""
file = open("files/students.txt", "a")

file.write("Status: Active\n")

file.close()

print("Data appended successfully!")