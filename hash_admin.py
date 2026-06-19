import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    UPDATE users
    SET password=?
    WHERE username='admin'
    """,
    (
        generate_password_hash(
            "admin123"
        ),
    )
)

conn.commit()
conn.close()

print("Admin Password Hashed")