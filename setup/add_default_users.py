import sqlite3

conn = sqlite3.connect(
    "database/security.db"
)

cursor = conn.cursor()

users = [

("admin","admin123","Admin"),

("operator","operator123","Operator"),

("viewer","viewer123","Viewer")

]

cursor.executemany(

"""
INSERT INTO users(
username,
password,
role
)

VALUES(?,?,?)
""",

users

)

conn.commit()

conn.close()

print("Users Added")