#!/usr/bin/env python3
"""Late Line, Big Laugh — writes one funny late-to-work excuse to entry.txt.

Stdlib only. Output path resolution: ENTRY_OUTPUT, then OUTPUT_DIR /
MAKEFUN_OUTPUT_DIR, else /output/entry.txt. Paths are resolved relative to
this script's own directory, never the current working directory.
"""

import os

ENTRY_LINE = (
    "I was on time until my elevator stopped between floors "
    "and held a vote on whether to open."
)


def resolve_output_path():
    """Return the path entry.txt should be written to."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Gate check, mirroring the competition gate: 1-140 chars, not blank.
    assert 1 <= len(ENTRY_LINE) <= 140, "entry line outside 1-140 chars"
    assert ENTRY_LINE.strip(), "entry line must not be whitespace only"
    out_path = resolve_output_path()
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
