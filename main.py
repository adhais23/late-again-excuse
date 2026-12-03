"""The Late Again Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest one-line excuse for
being late to work again. Deterministic, stdlib only, no network.
Refuses to write (exit non-zero) if the line would fail the gate:
UTF-8 text, 1 to 159 characters, not only whitespace, single line.

Candidate one-liners considered in this session (culled ~90%):
- the smart fridge locking the front door until the milk was finished
- a funeral procession for a goldfish with a tiny coffin
- GPS rerouting through a parade, a wedding and a goose coup
- the elevator disagreeing about which floor was real
- a pigeon stealing the car keys and holding a press conference
- the shower drain filing a formal complaint
- a neighbour's rooster filing a noise complaint against the alarm clock
- the smart lock deciding its owner needs more fresh air
Kept: the goose. Original premise (not alarm, traffic or dog),
straight-faced, lands on its own, punch word last.
"""

import sys
from pathlib import Path

ENTRY = "A goose claimed my driveway as sovereign territory and I respect international law."

OUTPUT = Path("/output/entry.txt")


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate fail: entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate fail: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 159:
        print(f"gate fail: entry is {len(ENTRY)} chars, need 1-159", file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")  # raises on non-UTF-8; also proves encodability
    data.decode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)
    # Read back what was written and re-check the gate on the file itself.
    written = OUTPUT.read_bytes().decode("utf-8")
    if written != ENTRY or not 1 <= len(written) <= 159:
        print("gate fail: read-back does not match the validated entry", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({len(ENTRY)} chars, read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
