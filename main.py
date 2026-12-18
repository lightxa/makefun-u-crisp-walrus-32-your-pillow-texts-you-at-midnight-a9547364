"""Your Pillow Texts You at Midnight.

One short funny line: the midnight text from the thing you sleep on.
The pillow has spent an hour as the muffled audience for tomorrow's
argument, so its loyalty has quietly changed sides. That incident is
one only a pillow could report, and the twist lands on the last beat.
"""

import os

# The opening is pure midnight text register, so the line reads as a
# message before it reads as a joke.
OPENING = "u up? stop rehearsing tomorrow's argument into me; "

# The closing beat flips the pillow from loyal confidant to traitor,
# and the final period gives it the deadpan snap the brief asks for.
CLOSING = "an hour in, i'm starting to take your boss's side."

LINE = OPENING + CLOSING


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
