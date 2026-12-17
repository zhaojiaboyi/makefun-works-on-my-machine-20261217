#!/usr/bin/env python3
"""Write the make.fun entry line to the configured output directory."""

import os
import tempfile
from pathlib import Path


LINE = 'It worked on my machine because my machine, unlike production, has seen my code before and lowered its expectations.'


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    if len(LINE) > 280:
        raise ValueError("LINE must be at most 280 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    fd, temp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as temp_file:
            temp_file.write(LINE + "\n")
            temp_file.flush()
            os.fsync(temp_file.fileno())
        # Set the final mode before the atomic replace so entry.txt is
        # never briefly visible with mkstemp's restrictive 0600 mode.
        temp_path.chmod(0o644)
        os.replace(temp_path, output_path)
    finally:
        temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
