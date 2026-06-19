import hashlib
import json
import os

username = input("Create Username: ")
password = input("Create Password: ")

hashed_password = hashlib.sha256(
    password.encode()
).hexdigest()

if os.path.exists("users.json"):

    with open("users.json","r") as f:
        users = json.load(f)

else:
    users = {}

users[username] = hashed_password

with open("users.json","w") as f:
    json.dump(users,f,indent=4)

print("✅ User Registered Successfully")