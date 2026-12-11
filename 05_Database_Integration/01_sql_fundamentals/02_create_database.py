"""
Demostrates creating a new database file programmatically.
"""
import sqlite3
import os 

DB_NAME= "my_database.db"

#Remove existing db for clean start
if os.path.exists(DB_NAME): 
    os.remove(DB_NAME)

conn = sqlite3.connect(DB_NAME)
print(f"Database '{DB_NAME}' created successfully")
conn.close()