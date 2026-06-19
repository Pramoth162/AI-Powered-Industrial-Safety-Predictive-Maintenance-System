import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS users(

id INTEGER PRIMARY KEY,

username TEXT,

password TEXT,

role TEXT

)

""")

conn.commit()

conn.close()

print("Users Table Created")