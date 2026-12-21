"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus. Saw those typing dots for 4 minutes, "
    "then you deleted it. Money, truck, or tattoo: no. -Dad"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
