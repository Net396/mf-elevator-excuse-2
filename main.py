"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

One line, at most 160 characters, written to entry.txt.
The line: the elevator's excuse: it is shielding the passenger from the boss upstairs.
"""
import os

TEXT = (
    "I stopped between 11 and 12 on purpose: your boss just shouted your name upstairs, and I am giving you three quiet minutes to breathe."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
