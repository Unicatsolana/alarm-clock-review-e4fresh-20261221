"""One-line alarm clock review entry.

Writes the review to /output/entry.txt, creating the directory when the
grader has not. The line is 97 characters, inside the 1-140 gate.
"""

import os

REVIEW = (
    "Tried an exorcism: the priest heard the 6:30 shriek, "
    "blessed the snooze button, left before 6:39."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-140 characters on one line.
    assert 1 <= len(REVIEW) <= 140
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
