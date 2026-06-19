import os

for root, dirs, files in os.walk("."):

    for file in files:

        if file.endswith(".py"):

            path = os.path.join(
                root,
                file
            )

            try:

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as f:

                    content = f.read()

                    if (
                        "INSERT INTO logs"
                        in content
                    ):

                        print(path)

            except:
                pass