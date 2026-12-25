"""One line from a family robot that misread mince pie."""

import os
from pathlib import Path

LINE = (
    "My sensor read 'mince pie' as 'mine, see? pie' - "
    "I followed the label exactly, and I'm sorry: it was delicious."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# Revision: Mine, See? Pie - the robot excuse, revised for thinking_revised.
# The mince pie was not eaten by me; the robot, seeing it cooling, helpfully
# "tidied" it away slice by slice, leaving only crumbs and this excuse.
