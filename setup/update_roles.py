import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    UPDATE users
    SET role='ADMIN'
    WHERE username='admin'
    """
)

cursor.execute(
    """
    UPDATE users
    SET role='OPERATOR'
    WHERE username='operator'
    """
)

cursor.execute(
    """
    UPDATE users
    SET role='VIEWER'
    WHERE username='viewer'
    """
)

conn.commit()
conn.close()

print("Roles Updated")