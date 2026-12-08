"""One Sentence That Fixes Coding Agents -- make.fun entry.

Writes a single system-prompt line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The line targets the hallucinated-API
failure mode: the agent must check a call against the real code before
using it, and say so when the check comes back empty.
"""

import os

LINE = (
    "Before calling a non-stdlib function you haven't read this session, "
    "open its source in the repo or installed package and check your call "
    "against it; if you can't find it, say so rather than guess."
)

# Self-check: the sealed gate rejects anything outside 1-200 chars,
# so refuse to write an invalid entry rather than emit one silently.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(path)


if __name__ == "__main__":
    main()
