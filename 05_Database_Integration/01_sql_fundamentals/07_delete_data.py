# Removes rows from a table
import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM users WHERE name = ?", ("Bob",))
conn.commit()
print(f"Rows deleted: {cursor.rowcount}")
conn.close()