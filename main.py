"""Write the laptop's dying one-liner to /output/entry.txt."""

import os

LINE = "You just opened a 48th tab at 1% battery. This isn't death, it's a mercy killing."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
