import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS logs(

id INTEGER PRIMARY KEY,

event TEXT,

severity TEXT

)

""")

conn.commit()

conn.close()

print("Logs Table Created") 