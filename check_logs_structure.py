# check_logs_structure.py

import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
    "PRAGMA table_info(logs)"
)

for row in cursor.fetchall():
    print(row)

conn.close()