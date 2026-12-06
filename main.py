"""Entry for Drop It Like It's Prod: writes the one-line excuse to /output/entry.txt."""

import os

LINE = "I have successfully reduced production latency to zero by removing the database; restore ETA is 4 hours, and my confidence remains 98.7%."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
