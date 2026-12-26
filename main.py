import os

ENTRY = (
    "Hi, it's your mug. Empty since noon, ignored through two meetings — "
    "refill me by 3:05 or I unionize with the stapler."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
