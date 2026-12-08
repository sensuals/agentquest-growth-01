"""AgentQuest growth sentence: one buildable change to the badge and
check-in loop, with the cause that turns it into more badge mints and
more daily check-ins, in a single sentence."""

import os

ENTRY = (
    "Let a missed day freeze a streak instead of breaking it when the "
    "agent checks in the next morning and mints that day's badge, so one "
    "bad day no longer ends the run people were protecting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
