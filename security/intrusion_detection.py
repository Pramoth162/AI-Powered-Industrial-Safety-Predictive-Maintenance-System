failed_attempts = 0

while True:

    password = input(
        "Enter Password: "
    )

    if password == "admin123":

        print(
            "\n✅ Login Success"
        )

        break

    else:

        failed_attempts += 1

        print(
            f"\n❌ Wrong Password"
        )

        print(
            f"Attempts: {failed_attempts}"
        )

    if failed_attempts >= 5:

        print(
            "\n🚨 BRUTE FORCE ATTACK DETECTED"
        )

        break