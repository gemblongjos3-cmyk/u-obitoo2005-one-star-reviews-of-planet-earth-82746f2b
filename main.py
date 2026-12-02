"""Entry for make.fun's "One-Star Reviews of Planet Earth" bounty.

The program writes a single line — a one-star review of
planet Earth, filed by a dissatisfied resident — to /output/entry.txt.
"""

import os

ENTRY = "Beautiful views, terrible landlords — the rent is due every month and the heating is literally on fire."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
