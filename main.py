#!/usr/bin/env python3
"""Drama Queen Houseplant entry for @syukuran.

Writes one line, in the voice of a neglected houseplant, to
/output/entry.txt (OUTPUT_DIR overrides the directory for local checks).
"""
import os

ENTRY = (
    "19 days unwatered and you call me 'low-maintenance'? Darling, "
    "I pay rent in oxygen — this isn't neglect, it's eviction by dehydration."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
