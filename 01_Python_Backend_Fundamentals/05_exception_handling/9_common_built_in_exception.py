# ValueError
try:
    age = int("hello")

except ValueError:
    print("Invalid age!")

#IndexError
try:
    numbers = [10, 20, 30]

    print(numbers[5])

except IndexError:
    print("List index does not exist.")

#KeyError
try:
    student = {
        "name": "Milan",
        "age": 22
    }

    print(student["address"])

except KeyError:
    print("Dictionary key not found.")