"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one funny line about the moment a phone hits 1% battery
and dies to /output/entry.txt. The bounty gate accepts UTF-8 text of
1-140 characters on a single line, so the line is validated before it
is written; if /output is unavailable (e.g. running locally), the line
is printed to stdout instead.
"""
import os
import sys

LINE = "At 1%, I screenshotted directions before my phone died. Great, they're safe inside the problem."

MAX_CHARS = 140


def check(line):
    if not line.strip():
        raise SystemExit("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")


def main():
    check(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError as exc:
        # No writable /output here: fall back to stdout so the line is
        # still visible when running the program by hand.
        print(f"warning: could not write /output/entry.txt ({exc})", file=sys.stderr)
    print(LINE)


if __name__ == "__main__":
    main()
