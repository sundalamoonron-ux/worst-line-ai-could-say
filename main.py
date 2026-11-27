"""The Worst Line an AI Could Say.

Writes one original pickup line — the worst an AI could plausibly
deliver — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set). The line is exactly 92 characters, well inside the
140-character gate, with no trailing newline so the file holds
precisely the judged text.
"""

import os

LINE = "I rate our compatibility 10 out of 10, which is the maximum, which I set, just now, for you."


def main():
    # Self-check against the competition gate: 1-140 UTF-8 characters.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank or padded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
