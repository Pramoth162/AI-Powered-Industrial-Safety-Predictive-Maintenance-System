import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

try:

    cursor.execute(
        """
        ALTER TABLE users
        ADD COLUMN failed_attempts INTEGER DEFAULT 0
        """
    )

except:
    pass

try:

    cursor.execute(
        """
        ALTER TABLE users
        ADD COLUMN locked INTEGER DEFAULT 0
        """
    )

except:
    pass

conn.commit()
conn.close()

print(
    "Security Columns Added"
)