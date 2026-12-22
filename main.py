#!/usr/bin/env python3
"""Write the houseplant's annual performance review to /output/entry.txt.

Stdlib only, no network, deterministic: the same one line every run.
Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space. The line below is 195 characters (196 with the
trailing newline), so it passes either way the gate counts.
"""

import os

# Revision 1: v1 was a generic complaint any plant could file ("forget
# to water me... leaves turning yellow"). Rebuilt it as a real appraisal:
# a split rating, specific evidence (guest-day floods, nine-day absences,
# hallway light), and leaves that resigned.
# Revision 2: "needs improvement at watering" was too narrow and the line
# ended on the evidence with no verdict. Broadened the failing grade to
# "anything with a schedule" (the twist: the one skill is apologizing),
# made the leaves yellow before resigning so the yellowing is on record,
# and closed with the appraisal verdict -- a PIP, not a bigger pot.
# Revision 3: tightened to concrete "calendars", paired the evidence as
# floods vs droughts (clearer than absences), and gave the leaves an HR
# punchline -- they resigned without notice.
LINE = (
    "Exceeds expectations at apologizing, needs improvement at calendars: "
    "guest-day floods, nine-day droughts, hallway light — three leaves "
    "yellowed and resigned without notice. PIP, not a bigger pot."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
