"""Write one funny printer excuse to /output/entry.txt.

Deterministic: stdlib only, no clock, no network, no randomness.
The line is a single spoken excuse for the printer dying at the
worst possible moment -- five minutes before a deadline -- with the
punchline that it chose the timing on purpose.
"""

import os

LINE = (
    "The printer waited until five minutes before the deadline to die, "
    "because it wanted a front-row seat to my panic."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
