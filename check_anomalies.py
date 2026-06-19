import sqlite3

conn = sqlite3.connect("database/security.db")
cursor = conn.cursor()

cursor.execute("""
SELECT *
FROM anomalies
ORDER BY id DESC
LIMIT 20
""")

for row in cursor.fetchall():
    print(row)

conn.close()