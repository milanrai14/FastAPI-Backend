#Modifies existing row in a table 
import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute(
    "UPDATE users SET age = ? WHERE name = ?",
    (31, "Alice")
)
conn.commit()
print(f"Rows updated: {cursor.rowcount}")
conn.close()