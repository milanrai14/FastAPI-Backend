#Creates a CSV file and writes multiple student records using the csv module.

import csv

students = [
    ["Name", "Age", "Course"],
    ["Milan", 22, "Computing"],
    ["Ram", 23, "IT"],
    ["Hari", 21, "Computing"]
]

with open("files/students.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerows(students)

print("CSV data written successfully!")