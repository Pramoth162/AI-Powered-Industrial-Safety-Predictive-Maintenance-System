import hashlib
import json

username = input("Username: ")
password = input("Password: ")

hashed_password = hashlib.sha256(
    password.encode()
).hexdigest()

with open("users.json","r") as f:
    users = json.load(f)

if username in users and users[username] == hashed_password:

    print("✅ Login Success")

else:

    print("❌ Login Failed")