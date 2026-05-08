import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT,
    role TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS test_result(
    user_id INTEGER,
    score INTEGER,
    percentage REAL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    rating INTEGER,
    comments TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS student_profile (
    user_id INTEGER PRIMARY KEY,
    roll_no TEXT,
    course TEXT,
    branch TEXT,
    cgpa TEXT,
    skills TEXT
)
""")


conn.commit()
conn.close()
print("Database created successfully")
