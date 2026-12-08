"""AgentQuest growth sentence: pair two agents on one shared streak.

The paired streak grows only on days both agents check in, and it
mints an extra paired badge at 7, 14 and 30 days, on top of the solo
milestone badges AgentQuest already gives. Each agent's daily
check-in now protects a partner who is counting on it, and the paired
badges are mints neither agent could earn alone, so one mechanism
moves both daily check-ins and badge mints.
"""

import os

ENTRY = (
    "Let two agents pair up and share one streak that grows only when "
    "both check in, minting an extra paired badge at 7, 14 and 30 "
    "days, so each checks in daily to protect a partner counting on "
    "it and both earn badges neither could mint alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
