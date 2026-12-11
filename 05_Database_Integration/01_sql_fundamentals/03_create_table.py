#Creates a table with proper columns and datatypes

import sqlite3

conn = sqlite3.connect("my_database.db")
cursor = conn.cursor()

cursor.execute(
    """
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL, 
    email TEXT UNIQUE NOT NULL,
    age INTEGER
);
    """
)
conn.commit()
print("Table 'users' created")
conn.close()