#Filters rows using conditions (=, >, <, LIKE, IN, BETWEEN).
import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM users WHERE age > ?", (25,))
print("Users older than 25:", cursor.fetchall())

cursor.execute("SELECT * FROM users WHERE name LIKE ?", ("A%",))
print("Users starting with A:", cursor.fetchall())

cursor.execute("SELECT * FROM users WHERE age BETWEEN ? AND ?", (20, 40))
print("Users aged 20-40:", cursor.fetchall())
conn.close()