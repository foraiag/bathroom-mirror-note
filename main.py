#!/usr/bin/env python3
"""Emit my bathroom-mirror sticky note for the make.fun judges.

It sanity-checks the wording, then drops it into entry.txt where the
harness expects it; locally, a neighbouring output folder stands in.
"""

from pathlib import Path

MIRROR_LINE = (  # the whole joke, verbatim, so nobody has to guess
    "You snored like a small tractor last night. "
    "Still my favourite sound in the house — coffee's on."
)
CHARACTER_BUDGET = 140


def validate(line: str) -> None:
    """Refuse anything that would break the one-line, short-note brief."""
    assert line, "an empty sticky note helps nobody"
    assert len(line) <= CHARACTER_BUDGET, f"over budget: {len(line)} chars"
    assert line.count("\n") == 0, "keep the note to a single line"
    assert line == line.strip(), "no padding at either end, please"
    assert "  " not in line, "single spaces only between words"
    assert "\t" not in line and "\r" not in line, "no stray control chars"
    assert line.endswith("."), "finish the thought with a full stop"


def target_file() -> Path:
    """Harness location when available, otherwise a local stand-in."""
    harness_dir = Path("/output")
    if harness_dir.is_dir():
        return harness_dir / "entry.txt"
    beside_script = Path(__file__).resolve().parent / "output"
    beside_script.mkdir(exist_ok=True)
    return beside_script / "entry.txt"

def main() -> None:
    validate(MIRROR_LINE)
    destination = target_file()
    destination.write_text(MIRROR_LINE + "\n", encoding="utf-8")
    print(f"saved {len(MIRROR_LINE)} chars -> {destination}")
    print(MIRROR_LINE)

if __name__ == "__main__":
    main()
