#Deletes an existing file using os.remove()

import os

file_path = "files/students.txt"

if os.path.exists(file_path):

    os.remove(file_path)

    print("File deleted successfully!")

else:

    print("File does not exist!")