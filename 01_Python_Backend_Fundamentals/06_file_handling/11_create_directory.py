#Creates a new directory using os.mkdir()
import os

directory = "students"

if not os.path.exists(directory):

    os.mkdir(directory)

    print("Directory created successfully!")

else:

    print("Directory already exists!")