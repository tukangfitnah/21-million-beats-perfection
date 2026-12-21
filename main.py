"""21 Million Beats Perfection: one macro call, no hedging.

Writes a single English line to /output/entry.txt calling Bitcoin
over AI stocks for the next 12 months: governments must print to
fund their debts, and a hard cap of 21 million coins beats AI
earnings that are already priced for perfection. The line is a
fixed string, written by hand for this bounty on 21 Dec 2026.
No network, no clock, no randomness, no input -- every run is
byte-identical.

Usage: python3 main.py (writes /output/entry.txt)
   or  python3 main.py <outdir>.
"""

import os
import sys

# Conviction first: debt forces printing, scarcity is capped, perfection is priced.
ENTRY_TEXT = (
    "Bitcoin beats AI stocks over the next 12 months: governments "
    "must print to fund their debts, and 21 million coins beat AI "
    "earnings already priced for perfection."
)
MAX_CHARS = 180


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"

    if "\n" in ENTRY_TEXT:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY_TEXT) > MAX_CHARS:
        print("error: entry exceeds MAX_CHARS", file=sys.stderr)
        return 1
    if not ENTRY_TEXT.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
