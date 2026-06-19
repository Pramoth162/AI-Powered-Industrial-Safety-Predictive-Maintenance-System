import jwt
import datetime

secret_key = "industrial5_secret"

payload = {
    "username": "pramoth",
    "role": "admin",
    "exp": datetime.datetime.utcnow()
           + datetime.timedelta(minutes=30)
}

token = jwt.encode(
    payload,
    secret_key,
    algorithm="HS256"
)

print("\nJWT Token:\n")
print(token)