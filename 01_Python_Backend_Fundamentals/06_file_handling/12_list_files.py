"""
Displays all files and folders inside a specified directory using os.listdir()

"""
import os

directory = "files"

if os.path.exists(directory):

    items = os.listdir(directory)

    for item in items:

        print(item)

else:

    print("Directory does not exist!")