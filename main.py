"""
make.fun entry: agent-week

Writes the one-line entry to /output/entry.txt.
"""

import os

# Chosen because the week escalates from routine tasks to a stale-ticket realization.
ENTRY = "Monday I summarized a meeting, Wednesday I apologized to a database, Friday I finally understood the ticket—it was from last month."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
