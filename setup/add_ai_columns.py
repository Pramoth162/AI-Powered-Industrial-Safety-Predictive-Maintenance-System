import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

try:
    cursor.execute(
        """
        ALTER TABLE sensor_data
        ADD COLUMN ai_status TEXT
        """
    )
except:
    pass

try:
    cursor.execute(
        """
        ALTER TABLE sensor_data
        ADD COLUMN confidence REAL
        """
    )
except:
    pass

conn.commit()
conn.close()

print("AI columns added")