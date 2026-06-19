import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
"""
INSERT INTO sensor_data(
temperature,
humidity,
gas,
flame
)

VALUES(
?,?,?,?
)
""",
(
35,
60,
220,
"OFF"
)
)

conn.commit()

conn.close()

print("Sensor Data Added")