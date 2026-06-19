import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute(
"""
INSERT INTO logs(
event,
severity
)

VALUES(
?,
?
)
""",
(
"Brute Force Attack",
"HIGH"
)
)

conn.commit()

conn.close()

print("Log Added Successfully")