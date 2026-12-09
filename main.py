#!/usr/bin/env python3
"""Write the agent's commit message to entry.txt.

The entry is one short line: the funniest commit message an AI agent
could write after its "small refactor" quietly touched 214 files.

The program reads the output folder from the MAKEFUN_OUTPUT_DIR
environment variable (falling back to /output), creates it if needed, and
writes exactly the line below to entry.txt as UTF-8 with no trailing
newline. The grader reads the file as another user, so the file is made
world-readable (0644) right after it is written. It never changes the
output folder's permissions or owner: it only makes the folder and
writes the file.
"""

import os

LINE = (
    "refactor: small cleanup, 214 files; "
    "took 11 minutes, will take 3 weeks to review"
)


def check_line(line: str) -> None:
    """Refuse to write a line the bounty gate would reject."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(entry_path, 0o644)
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt does not hold exactly the chosen line")
    if os.stat(entry_path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt is not world-readable (0644)")


if __name__ == "__main__":
    main()
