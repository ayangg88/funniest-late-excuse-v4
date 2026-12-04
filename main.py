"""Write the kettle's enlightenment excuse as one deterministic sentence."""

from pathlib import Path

# THE ENTRY LINE — swap this one constant to change the submitted excuse.
ENTRY = "My kettle achieved enlightenment, refused to boil, and I stayed to witness its first sermon."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
