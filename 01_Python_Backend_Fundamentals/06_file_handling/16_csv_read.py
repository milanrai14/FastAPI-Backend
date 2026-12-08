#Reads CSV records using csv.reader().
import csv

with open("files/students.csv", "r") as file:

    reader = csv.reader(file)

    for row in reader:

        print(row)