"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting" bounty.

The program writes a one-line excuse for skipping a meeting to
/output/entry.txt.
"""

import os

ENTRY = "My calendar invited me to a meeting with myself at the same time, and I never say no to me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
