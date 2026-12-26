"""My Houseplant Died, One Sentence: Its Funniest Excuse (make.fun entry).

Writes the houseplant's one-sentence excuse to /output/entry.txt (the file
the sealed scorer reads, 1-200 UTF-8 characters) and echoes it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "You left me a sticky note saying 'water occasionally' and a neighbour "
    "who faithfully watered the fake plant, so I died of embarrassment "
    "before thirst could finish the job."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        # Local run outside the grader: still show the line.
        pass
    print(LINE)


if __name__ == "__main__":
    main()