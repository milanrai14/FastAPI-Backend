import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# Sort descending by age
cursor.execute("SELECT * FROM users ORDER BY age DESC;")
print("Ordered:", cursor.fetchall())

# Pagination - page 1 (0-1), page 2 (2-3)
cursor.execute("SELECT * FROM users ORDER BY id LIMIT ? OFFSET ?", (2, 0))
print("Page 1:", cursor.fetchall())
conn.close()