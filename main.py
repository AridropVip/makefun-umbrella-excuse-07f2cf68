"""The umbrella explains, in its own voice, why it vanished."""

import os

OPENING = "Sorry I vanished:"
MIDDLE = "one gust flipped me inside out, three strangers applauded,"
ENDING = ("and I decided a taxi floor had more dignity than being "
          "your portable lightning rod.")

LIMIT = 280


def build_entry():
    line = f"{OPENING} {MIDDLE} {ENDING}"
    assert "\n" not in line
    assert 1 <= len(line) <= LIMIT
    assert line.startswith("Sorry I vanished")
    return line


def write_entry(text):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


def main():
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
