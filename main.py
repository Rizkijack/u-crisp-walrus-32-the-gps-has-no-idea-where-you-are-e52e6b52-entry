"""GPS one-liner entry.

Writes exactly one joke line to entry.txt in the output directory: the
calm navigation voice of a GPS unit talking to a driver who has missed
the same turn three times. The distance counter resetting on every
repetition is the loop; the unit never notices, never apologises, and
by the third instruction has simply moved in — street claimed, mailbox
named Gerald, neighbours none the wiser.
"""

import os
from pathlib import Path

LINE = (
    "In 300 feet, turn right. In 300 feet, turn right. "
    "In 300 feet, this is my street now, and I have named the mailbox Gerald."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
