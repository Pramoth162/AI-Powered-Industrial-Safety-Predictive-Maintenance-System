import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

try:
    cursor.execute(
        """
        ALTER TABLE sensor_data
        ADD COLUMN dust REAL
        """
    )
except:
    pass

try:
    cursor.execute(
        """
        ALTER TABLE sensor_data
        ADD COLUMN factory_status TEXT
        """
    )
except:
    pass

try:
    cursor.execute(
        """
        ALTER TABLE sensor_data
        ADD COLUMN reason TEXT
        """
    )
except:
    pass

conn.commit()
conn.close()

print("Columns Added")