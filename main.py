"""2 A.M. bank text one-liner — make.fun bounty entry.

Writes the bank account's 2 A.M. text to /output/entry.txt and prints it.
"""

import os

LINE = "It's 2 A.M. You just bought a $189 karaoke machine. I'm your bank account, not your therapist, but even I know we're singing our way into overdraft."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
