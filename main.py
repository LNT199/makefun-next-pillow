"""Write a one-line excuse to the output file."""

import os

ENTRY = "It works on my machine because every alert still texts my personal number — at 3:12 a.m. my wife Maya read 'database down' off my lock screen and paged me from the next pillow."


def main():
    text = ENTRY.strip()
    written = []
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
        written.append("/output/entry.txt")
    except OSError:
        pass
    try:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
        written.append("./entry.txt")
    except OSError:
        pass
    print(text)
    print(f"({len(text)} chars, written to: {', '.join(written) or 'nowhere'})")


if __name__ == "__main__":
    main()
