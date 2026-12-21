#!/usr/bin/env python3
"""Write the one-line snooze excuse for the make.fun competition.

The judge sees only the words, so the whole entry is a single
sentence: a sleepy person pleads with the alarm, blaming a blanket
that has taken legal custody of them. The hearing, conveniently,
ends in exactly five minutes.
"""

import os
from pathlib import Path

LINE = (
    "Please, alarm, my blanket just filed for custody of me, "
    "and I legally can't leave until the hearing ends in five minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
