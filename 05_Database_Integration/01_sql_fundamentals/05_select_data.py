# Retrieves rows from a table.
import sqlite3
conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()


cursor.execute("SELECT * FROM users;")
rows = cursor.fetchall()

for row in rows:
    print(row)

#Fetch one 
cursor.execute("SELECT * FROM users LIMIT 1;")
print("First row: ", cursor.fetchone())

conn.close()