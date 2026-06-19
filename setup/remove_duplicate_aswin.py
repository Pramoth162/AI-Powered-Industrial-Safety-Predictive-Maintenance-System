import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    DELETE FROM users
    WHERE id=6
    """
)

conn.commit()
conn.close()

print(
    "Duplicate User Removed"
)