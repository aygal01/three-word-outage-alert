"""Print a three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Prod Ate Deploy (then asked for seconds)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")
    print(ALERT)


if __name__ == "__main__":
    main()
