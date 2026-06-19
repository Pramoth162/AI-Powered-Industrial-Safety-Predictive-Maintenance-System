import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM anomalies
ORDER BY id DESC
LIMIT 20
""")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()