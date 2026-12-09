"""AgentQuest growth sentence: partner pools ordered by stamp runs.

Partner projects fill their allowlist and drop spots from a pool
ordered by each badge's run of consecutive check-in stamps. A hunter
must mint a first badge to join the line, and every daily check-in
builds the run that holds a place near the front, while one missed
day drops the hunter to the back. One mechanism moves both numbers:
first badges get minted to enter the pool, and check-ins happen
every day to protect a place in it.
"""

import os

ENTRY = (
    "Let partner projects fill their allowlist and drop spots from a "
    "pool ordered by each badge's run of consecutive check-in stamps, "
    "so their hunters must mint a first badge to join the line and "
    "check in every day or fall to the back of it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
