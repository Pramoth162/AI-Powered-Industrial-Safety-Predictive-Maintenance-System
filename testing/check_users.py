import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    SELECT id,
           username,
           role
    FROM users
    """
)

for row in cursor.fetchall():
    print(row)

conn.close()