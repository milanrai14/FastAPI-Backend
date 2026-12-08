#Checks whether a file exists using the os module

import os

file_path = "files/students.txt"

if os.path.exists(file_path):

    print("File exists!")

else:

    print("File does not exist!")