import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

try:

    cursor.execute(
        """
        ALTER TABLE logs
        ADD COLUMN timestamp TEXT
        """
    )

    print(
        "Timestamp Column Added"
    )

except Exception as e:

    print(
        "Already Exists"
    )

conn.commit()
conn.close()