"""
Inserts rows into a table using parameterized queries (prevents SQL injection).

"""
import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# Single insert
cursor.execute(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    ("Alice", "alice@example.com", 30)
)

# Multiple inserts
users = [
    ("Bob", "bob@example.com", 25),
    ("Charlie", "charlie@example.com", 35),
]
cursor.executemany(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)", users
)

conn.commit()
print(f"Inserted {cursor.rowcount} rows.")
conn.close()