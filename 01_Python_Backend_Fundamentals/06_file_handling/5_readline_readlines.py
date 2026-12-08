"""
readline() reads one line, while readlines() reads all lines and returns them as list
"""
# Using readline()

with open("files/students.txt", "r") as file:

    print(file.readline())
    print(file.readline())


# Using readlines()

with open("files/students.txt", "r") as file:

    lines = file.readlines()

    print(lines)