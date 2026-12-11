"""Write the entry text to /output/entry.txt."""

import os

ENTRY = (
    "My phone at 1% outlasted my dignity: it clung on for 40 minutes, then died halfway through typing 'I love y—' to my mom."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
