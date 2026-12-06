"""Write the one-line forecast for make.fun's 'The 2027 Chaos Forecast Open' bounty.

The forecast is one concrete, quotable scene: a checkout queue spilling out of
the shop while prices move faster than the cashier can read them — chaos traced
to prices, the thing ordinary people feel first in an economic crisis.
"""

import os

# The entry, rebuilt from named parts so the scene and the shock are visible.
SCENE = "In 2027 the checkout queue stretches past the car park"
SHOCK = "while the price board changes faster than the cashier can read it"

LINE = f"{SCENE} {SHOCK}."

assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not start or end with whitespace"
assert LINE.endswith("it."), "the scene must close on the unreadable price board"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
