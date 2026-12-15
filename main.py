#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "The $20 Lesson: One Line"
($2, https://make.fun/bounty/u-destro82d-the-20-lesson-one-line-8f4a2761),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. Exact amount under $20, a specific scene (forgotten free trial, 2019), a concrete consequence with duration (alarm for every trial, six years, zero surprise charges), and a closing turn that sharpens the opening.
"""

import os
from pathlib import Path

LINE = "In 2019 I lost $17 to a 'free trial' I forgot to cancel, so I now set a phone alarm for every trial - six years, zero surprise charges; the $17 wasn't the price, forgetting was."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
