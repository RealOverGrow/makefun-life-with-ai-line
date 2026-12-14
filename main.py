#!/usr/bin/env python3
"""One funny line about daily life with AI assistants (<=140 chars).

Prints exactly the one line. If OUTPUT_DIR is set, also writes it to
$OUTPUT_DIR/entry.txt for judges that read a file instead of stdout.
"""
import os

ENTRY = (
    "My AI apologizes so sweetly for inventing my flight that I end "
    "up comforting it: 'No, no — the imaginary layover in Denver "
    "was lovely.'"
)


def main() -> None:
    # Gate: single line, 1-140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    assert ENTRY.strip() and "\n" not in ENTRY
    print(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
