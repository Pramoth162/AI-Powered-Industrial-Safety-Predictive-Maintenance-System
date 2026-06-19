import hashlib
import jwt
import datetime

# ==========================
# USER DATABASE
# ==========================

users = {
    "admin": {
        "password":
        hashlib.sha256(
            "admin123".encode()
        ).hexdigest(),

        "role":"admin"
    },

    "operator": {
        "password":
        hashlib.sha256(
            "operator123".encode()
        ).hexdigest(),

        "role":"operator"
    },

    "viewer": {
        "password":
        hashlib.sha256(
            "viewer123".encode()
        ).hexdigest(),

        "role":"viewer"
    }
}

# ==========================
# LOGIN
# ==========================

username = input("Username: ")
password = input("Password: ")

hashed = hashlib.sha256(
    password.encode()
).hexdigest()

if (
    username in users and
    users[username]["password"] == hashed
):

    print("\n✅ Login Success")

    role = users[username]["role"]

else:

    print("\n❌ Login Failed")

    exit()

# ==========================
# JWT TOKEN
# ==========================

secret_key = "industrial5_secret"

token = jwt.encode(
{
    "username":username,
    "role":role,
    "exp":
    datetime.datetime.utcnow()
    + datetime.timedelta(
        minutes=30
    )
},
secret_key,
algorithm="HS256"
)

print("\nJWT Token:")
print(token)

# ==========================
# DASHBOARD
# ==========================

print("\n===================")
print("CYBER DASHBOARD")
print("===================")

print("User :", username)
print("Role :", role)

# ==========================
# RBAC
# ==========================

permissions = {

    "admin":
    ["read","write","delete"],

    "operator":
    ["read","write"],

    "viewer":
    ["read"]
}

print("\nPermissions:")

for p in permissions[role]:

    print("-",p)
    failed_logins = 6

if failed_logins >= 5:

    print(
      "\n🚨 BRUTE FORCE ATTACK DETECTED"
    )