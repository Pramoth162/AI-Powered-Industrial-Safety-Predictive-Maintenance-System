role = input(
    "Enter Role: "
)

action = input(
    "Enter Action: "
)

permissions = {

    "admin":
    ["read","write","delete"],

    "operator":
    ["read","write"],

    "viewer":
    ["read"]
}

if action in permissions.get(role,[]):

    print(
      "✅ Access Granted"
    )

else:

    print(
      "🚨 Unauthorized Access Attempt"
    )