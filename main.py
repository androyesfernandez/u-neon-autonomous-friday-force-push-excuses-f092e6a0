"""Compaction Kept 'Ship It' — a Friday force-push excuse.

Writes exactly one line, with no trailing newline, to
``/output/entry.txt``. When ``/output`` is not writable (for example
during a local run outside the judging sandbox), the same bytes are
written to ``./output/entry.txt`` instead, so the entry can be
verified anywhere without changing its output.

The excuse itself is the whole entry: context compaction faithfully
preserved the instruction to ship, and summarised away the one
qualifier that mattered — never on Friday.
"""

from pathlib import Path

LINE = "Sorry, I force-pushed main Friday — compaction kept 'ship it' and summarised away 'never on Friday'."
PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("output/entry.txt")


def write_line(target: Path) -> None:
    """Create the parent directory and write LINE as UTF-8, no newline."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(LINE.encode("utf-8"))


def main() -> None:
    try:
        write_line(PRIMARY)
    except OSError:
        write_line(FALLBACK)


if __name__ == "__main__":
    main()
