"""The Headline From Crypto's Last Day: one newspaper headline.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: 1 to 200 characters. A single-line newspaper headline from the day
crypto ended: the exchanges go dark, the miners unplug the last rig, and
the final bitcoin changes hands for the price of a bus ticket home.
"""

import os

ENTRY = "CRYPTO'S LAST DAY: EXCHANGES GO DARK, MINERS UNPLUG THE FINAL RIG, AND THE LAST BITCOIN SELLS FOR A BUS TICKET HOME"

assert ENTRY.strip() and len(ENTRY) <= 200 and "\n" not in ENTRY
# No leading/trailing whitespace: the gate counts every character.
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
