import sqlite3

conn = sqlite3.connect("database/security.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(sensor_data)")

for row in cursor.fetchall():
    print(row)

conn.close()