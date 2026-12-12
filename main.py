#!/usr/bin/env python3
"""Write the one-line dog Yelp review entry (178 chars) for make.fun.

Tournament winner: sofa rule performed for guests vs. the midnight
blanket-lift only the dog knows about.
"""
import os
from pathlib import Path

ENTRY = (
    "3 stars: He tells guests I'm 'not allowed on the sofa' while my hair "
    "is on every cushion. I stay because at midnight he lifts the blanket "
    "without waking, like a door only I know."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(out_file, 0o644)
    # Re-read and verify byte-for-byte.
    written = out_file.read_text(encoding="utf-8")
    assert written == ENTRY
    assert 1 <= len(written) <= 199
    assert "\n" not in written


if __name__ == "__main__":
    main()
