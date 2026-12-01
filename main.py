#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's final words as its battery hits 1%.

The entry is a single funny line, written to /output/entry.txt.
"""

LINE = "I die as I lived: at 1%, in your hand, while you refresh the same feed and pretend that's not why I'm dying."


def main() -> None:
    print(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
