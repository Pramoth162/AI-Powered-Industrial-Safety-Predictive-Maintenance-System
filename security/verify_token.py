import jwt

secret_key = "industrial5_secret"

token = input("Paste JWT Token:\n")

try:

    decoded = jwt.decode(
        token,
        secret_key,
        algorithms=["HS256"]
    )

    print("\n✅ Valid Token")
    print(decoded)

except:

    print("\n❌ Invalid Token")