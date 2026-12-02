# SPDX-License-Identifier: MIT
"""Last Words at 1 Percent: writes the entry line to /output/entry.txt."""

import os

LINE = (
    "Tell the charger I saw it move to the other room and I have made my "
    "peace. Also, your screen time report is a lie and we both know it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
