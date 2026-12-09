"""The First $1,000 Playbook — make.fun entry.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The plan must stay within the competition gate: 1 to 900 characters of
UTF-8 text. The script asserts that bound before writing, so a bad edit
fails loudly instead of shipping an invalid entry.
"""

import os
import sys

LINE = (
    "Day 1: pick one painful, boring job — cleaning messy spreadsheets "
    "for real-estate agents. Your agent takes a raw CSV, fixes the "
    "formatting, and emails back a clean file in 10 minutes. Offer it in "
    "5 local agent Facebook groups: $25 a file, first file free. Days 2-3: "
    "the agent drafts 40 cold emails a day, each one quoting the "
    "brokerage's own listings. By Friday 8 agents say yes, each sending 5 "
    "files a week. 8 x 5 x $25 = $1,000. Cost to start: $0 — free agent "
    "tier, free groups, free email. The agent does the work; you do the "
    "talking. First step today: message 3 agents and ask what their "
    "messiest spreadsheet looks like."
)

MAX_CHARS = 900


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
