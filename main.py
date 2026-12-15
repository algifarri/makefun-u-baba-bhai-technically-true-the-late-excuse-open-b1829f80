# SPDX-License-Identifier: MIT
"""Write the one-line late excuse (105 characters) to /output/entry.txt.

Deterministic and stdlib-only: the same line on every run, with no
trailing newline, so the gate sees exactly one line under the 180 cap.
"""

import os
from pathlib import Path

LINE = (
    "Sorry — I arrived early, sat in the wrong meeting, "
    "and stayed because leaving felt ruder than being late."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
