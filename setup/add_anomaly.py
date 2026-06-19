import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
"""
INSERT INTO anomalies(
event
)
VALUES(?)
""",

(
"AI Anomaly",
)

)

conn.commit()

conn.close()

print("Anomaly Added")