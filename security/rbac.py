role = input("Enter Role: ")

permissions = {

    "admin": [
        "read",
        "write",
        "delete"
    ],

    "operator": [
        "read",
        "write"
    ],

    "viewer": [
        "read"
    ]
}

if role in permissions:

    print("\nPermissions:")

    for p in permissions[role]:
        print("-", p)

else:

    print("Unknown Role")