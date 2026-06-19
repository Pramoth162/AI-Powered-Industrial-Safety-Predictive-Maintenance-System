import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    CREATE UNIQUE INDEX IF NOT EXISTS
    idx_username
    ON users(username)
    """
)

conn.commit()
conn.close()

print(
    "Username uniqueness enabled"
)