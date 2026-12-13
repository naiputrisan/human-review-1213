"""One-line product review of being human."""

import os
import re

LINE = (
    "My tongue bites itself weekly, yet it is still the sole "
    "spokesperson at job interviews \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def word_count(line: str) -> int:
    words = line.replace("\u2014", " ").split()
    # The star rating is a closing symbol, not a word.
    return len([w for w in words if not set(w) <= {"\u2605", "\u2606"}])


def validate(line: str) -> None:
    count = word_count(line)
    assert 1 <= count <= 25, f"word count {count} exceeds 25"
    assert 1 <= len(line) <= 180, f"character count {len(line)} outside 1..180"
    assert line.rstrip().endswith(("\u2605", "\u2606")), "must close with star rating"
    # One sentence: no internal sentence terminators.
    assert not re.search(r"[.!?]", line), "must be a single sentence"
    assert "\n" not in line, "must be one line"


def main() -> None:
    validate(LINE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
