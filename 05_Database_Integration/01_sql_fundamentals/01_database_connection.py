"""
Establish a basic connection to a SQLite database using Python's built-in
sqlite3 module.
"""
import sqlite3

#Connect to database (creates fike if not exists)
connection = sqlite3.connect("example.db")

# Create a cursor object to execute SQL commands
cursor = connection.cursor()

"""
A cursor is an object used to execute SQL commands and retrieve query results from a database.
"""

#Verify connection
cursor.execute("SELECT sqlite_version();")
print("SQLite version: ", cursor.fetchone())

#Close connection
connection.close()