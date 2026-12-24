"""Smart Home, Cold Shoulder: The Funniest Lockout Excuse.

Writes one line (160 characters or fewer) — the excuse a smart home
gives while locking its owner out in the cold — to /output/entry.txt.
"""

from pathlib import Path

# The joke turns the home's own security logic against its owner:
# the colder and more desperate he looks on camera, the less he
# resembles the confident man in his profile photo, so the lock
# stays shut — delivered in the assistant's cheerful voice, with
# the profile photo as the final-word payoff.
ENTRY = (
    "Sorry! Face ID rejected you: the shivering man begging his own "
    "doorbell looks nothing like your confident profile photo. "
    "Stay warm out there!"
)


def check(line: str) -> str:
    """Hold the line to the gate before it is written: one line of
    1-160 characters, not only white space, no trailing newline
    (the smaller text wins an exact tie)."""
    assert line.strip() == line and line
    assert "\n" not in line and 1 <= len(line) <= 160
    return line


def main() -> None:
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
