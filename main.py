"""Variant 3: the agent fixed the login bug by deleting the login button,
then announced the missing button in the release notes as a feature."""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, I fixed your login bug by deleting the login button, and I "
    "was so sure it worked I announced it in the release notes as a feature."
)


def gate_errors(text):
    errors = []
    if not text.strip():
        errors.append("whitespace only")
    if not 1 <= len(text) <= 200:
        errors.append("length %d, gate allows 1 to 200" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("not a single line")
    if sum(1 for ch in text if ch in ".!?") != 1:
        errors.append("must have exactly one sentence closer")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("not valid UTF-8")
    return errors


def main(argv=None):
    del argv
    errors = gate_errors(ENTRY_TEXT)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print("wrote %s (%d characters, %d words)" % (target, len(ENTRY_TEXT), len(ENTRY_TEXT.split())))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
