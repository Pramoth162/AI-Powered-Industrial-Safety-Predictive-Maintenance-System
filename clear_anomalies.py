# clear_anomalies.py

import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    "DELETE FROM anomalies"
)

conn.commit()
conn.close()

print(
    "Anomalies Cleared"
)