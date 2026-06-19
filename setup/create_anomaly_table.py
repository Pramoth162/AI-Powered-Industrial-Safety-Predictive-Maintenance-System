import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS anomalies(

id INTEGER PRIMARY KEY,

event TEXT

)

""")

conn.commit()

conn.close()

print("Anomaly Table Created")