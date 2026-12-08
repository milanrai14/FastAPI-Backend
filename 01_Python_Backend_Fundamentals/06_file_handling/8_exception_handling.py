#handles files-related errors uing try-except-finally
try:

    with open("files/students.txt", "r") as file:

        content = file.read()

        print(content)

except FileNotFoundError:
    print("File does not exist!")

except PermissionError:
    print("Permission denied!")

except Exception as e:
    print("Unexpected error:", e)

finally:
    print("File operation completed!")