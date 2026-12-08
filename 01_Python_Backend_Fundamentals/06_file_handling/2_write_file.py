#Writes data into a file using w mode. Existing content will be overwritten.

file = open("files/students.txt", "w")

file.write("Name: Milan\n")
file.write("Course: Computing\n")
file.write("College: IIC\n")

file.close()

print("Data written successfully!")