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