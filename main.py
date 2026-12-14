"""Write a one-sentence excuse for being late.

The line is a fixed, deterministic string inside the competition gate
(1 to 160 characters, one sentence). It is written to
/output/entry.txt, the path the competition harness reads, creating
the directory first so the program does not depend on the current
working directory.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late; my smart fridge refused to release my keys "
    "until I apologized to the expired yogurt."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the gate."""
    if not 1 <= len(line) <= 160 or "\n" in line or not line.strip():
        raise ValueError("line must be 1-160 characters on one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
