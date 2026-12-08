"""One Sentence to Grow AgentQuest -- make.fun entry.

Writes a single growth idea (one sentence) to /output/entry.txt.
Pure Python standard library only; no third-party packages.
"""

import os

SENTENCE = (
    "Award a limited-edition badge mint for every 7-day check-in streak, "
    "displayed on the profile, so players return daily to complete the "
    "streak and mint the next badge."
)

# The gate requires 1-240 UTF-8 characters, not only white space.
MAX_CHARS = 240


def main() -> None:
    if not 1 <= len(SENTENCE) <= MAX_CHARS or not SENTENCE.strip():
        raise ValueError("sentence fails the 1-240 character gate")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
