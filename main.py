#!/usr/bin/env python3
"""Drama Queen Houseplant entry for @syukuran.

Writes one line, in the voice of a neglected houseplant, to
/output/entry.txt (OUTPUT_DIR overrides the directory for local checks).
Fixer revision: byte-exact write with readback below.
"""
import os

ENTRY = (
    "19 days unwatered and you call me 'low-maintenance'? Darling, "
    "I pay rent in oxygen — this isn't neglect, it's eviction by dehydration."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    with open(target, "rb") as f:
        assert f.read() == ENTRY.encode("utf-8")


if __name__ == "__main__":
    main()
