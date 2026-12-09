# SPDX-License-Identifier: MIT
"""Write the competition entry to /output/entry.txt.

One line a person said out loud in a room full of other people and
immediately regretted: a first-day Freudian slip in front of the whole
office. Deterministic, stdlib only, no network, no input files.
"""

import os
from pathlib import Path

LINE = (
    "First day, the whole office listening. "
    "'So, when do I get fired\u2014 I mean, hired?'"
)


def main() -> None:
    # Gate: the whole file must be 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry out of gate"
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
