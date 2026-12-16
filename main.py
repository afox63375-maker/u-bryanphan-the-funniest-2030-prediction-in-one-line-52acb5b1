#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes a single wholesome, believable one-line prediction about
everyday life in 2030 to entry.txt in the grader's output folder.
"""

import os

# The prediction: the future automates everything in the meeting
# except the one sentence every meeting still needs a human for.
PREDICTION = (
    "In 2030, every meeting will have six AI note-takers, "
    "three AI presenters, and one human whose whole job is "
    "saying, 'Sorry, you were on mute.'"
)


def output_dir():
    """Folder the grader collects from; /output unless overridden."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
