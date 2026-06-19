# lock_test.py

import sqlite3

conn = sqlite3.connect("database/security.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE users
SET failed_attempts=5,
    locked=1
WHERE username='test'
""")

conn.commit()
conn.close()

print("Test User Locked")