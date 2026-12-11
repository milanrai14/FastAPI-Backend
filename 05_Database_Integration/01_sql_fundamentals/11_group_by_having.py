import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

# Setup: add 'department' column example
cursor.execute("ALTER TABLE users ADD COLUMN department TEXT;")
cursor.execute("UPDATE users SET department='Engineering' WHERE id IN (1,2);")
cursor.execute("UPDATE users SET department='Sales' WHERE id=3;")
conn.commit()

# Group and filter
cursor.execute("""
    SELECT department, COUNT(*) as total
    FROM users
    GROUP BY department
    HAVING COUNT(*) > 0;
""")
for row in cursor.fetchall():
    print(row)

conn.close()