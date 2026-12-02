"""Entry for make.fun's "One-Star Reviews of Planet Earth" bounty.

Earth reviewed as a rental: great views, a landlord who charges monthly,
and heating that is literally on fire.
One star, because the amenities do not excuse the landlord.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "Beautiful views, terrible landlords — the rent is due every month and the heating is literally on fire."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
