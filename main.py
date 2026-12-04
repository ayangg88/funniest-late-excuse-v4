"""Funniest Late Excuse — one-sentence entry.

The excuse: the elevator achieved sentience at 8:47 and, before letting
anyone ride down, held a formal vote on whether I deserved to go down.
Democracy, but make it vertical — and the elevator, it turns out, is a harsh judge of punctuality.
"""

from pathlib import Path

# THE ENTRY LINE — swap this one constant to change the submitted excuse.
ENTRY = "The elevator achieved sentience at 8:47 and held a vote on whether I deserved to go down."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
