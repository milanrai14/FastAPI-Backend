import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM users;")
print("Total users:", cursor.fetchone()[0])

cursor.execute("SELECT AVG(age), MIN(age), MAX(age) FROM users;")
avg_age, min_age, max_age = cursor.fetchone()
print(f"Avg: {avg_age}, Min: {min_age}, Max: {max_age}")
conn.close()