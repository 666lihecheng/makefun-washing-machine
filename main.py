import os

LINE = (
    "I said '1 minute remaining' fourteen minutes ago, locked the door, "
    "and made you stand there barefoot waiting for my little victory jingle. "
    "Who's the appliance now?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
