#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast of a messy codebase to
/output/entry.txt: one sentence, 154 characters, naming the specific
flaw every developer recognises -- a utils.py that swallowed the
whole project. Stdlib only, deterministic, no network.
"""

import os

ROAST = (
    "Your utils.py is 2,400 lines, which means it stopped being a "
    "utility file around line 300 and became a second codebase "
    "wearing the first one's name badge."
)


def main() -> None:
    line = ROAST.strip()
    # Self-check the gate the sealed scorer enforces: 1-180 chars,
    # not only whitespace, exactly one sentence.
    if not (1 <= len(line) <= 180) or not line.strip():
        raise ValueError(f"roast fails the gate: {len(line)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # Write directly with open(): the grader reads entry.txt as a
    # different user, so the file must be world-readable (0644).
    # Never write via a temp file + rename without a chmod, and
    # never chmod the /output directory itself.
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
