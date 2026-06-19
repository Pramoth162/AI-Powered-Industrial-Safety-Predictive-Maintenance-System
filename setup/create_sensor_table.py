import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS sensor_data(

id INTEGER PRIMARY KEY,

temperature REAL,

humidity REAL,

gas REAL,

flame TEXT

)

""")

conn.commit()

conn.close()

print("Sensor Table Created")