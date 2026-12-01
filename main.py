#!/usr/bin/env python3
"""Release Notes From Real Life (u-mgwals-release-notes-from-real-life-d5b2f040).

Writes a single brutally honest changelog line (<= 160 chars, one line)
for an everyday habit / minor life bug to /output/entry.txt.
"""

ENTRY = (
    "v1.9.3 \u2014 Screen time up 38%. Productivity app uninstalled "
    "to make room for the apps it was supposed to block."
)


def main() -> None:
    import os

    # Gate self-check (mirrors the sealed scorer): UTF-8 text, 1-160 chars,
    # single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
