import sqlite3

conn = sqlite3.connect("database/security.db")
cursor = conn.cursor()

cursor.execute(
    """
    SELECT temperature,
           humidity,
           gas,
           flame,
           ai_status,
           confidence
    FROM sensor_data
    ORDER BY id DESC
    LIMIT 1
    """
)

for row in cursor.fetchall():
    print(row)

conn.close()