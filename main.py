"""Write the one-line forecast for make.fun's 'The 2027 Chaos Forecast Open' bounty."""

import os

LINE = "In 2027 the checkout queue stretches past the car park while the price board changes faster than the cashier can read it."

assert 1 <= len(LINE) <= 140

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
