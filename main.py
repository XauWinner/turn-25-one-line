"""Turn $25 into more in 7 days: one line.

Writes a single concrete, lawful 7-day plan to /output/entry.txt.
Deterministic, no network, no randomness.
"""
import os

ENTRY = (
    # 48 cookies x $1.50 = $72 by day 7; $15 ingredients + $10 spare = $25.
    "Spend $15 on flour, sugar and lemons, bake 48 cookies tonight, "
    "sell at $1.50 outside the school gate tomorrow morning; if none sell, "
    "halve the price and move to the park \u2014 target $72 by day 7, "
    "spare $10 funds a second batch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
