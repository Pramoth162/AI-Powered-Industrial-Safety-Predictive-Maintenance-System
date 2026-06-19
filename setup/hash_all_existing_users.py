import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    """
    SELECT id,
           password
    FROM users
    """
)

users = cursor.fetchall()

for user in users:

    user_id = user[0]
    password = user[1]

    if not str(password).startswith("scrypt:"):

        hashed = generate_password_hash(
            password
        )

        cursor.execute(
            """
            UPDATE users
            SET password=?
            WHERE id=?
            """,
            (
                hashed,
                user_id
            )
        )

conn.commit()
conn.close()

print(
    "All Existing Passwords Hashed"
)