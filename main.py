# SPDX-License-Identifier: MIT
import os

# A thirty-minute sink soak that ran to December: surrender
# said out loud, drainage requested with the dishes.
LINE = (
    "Thirty minutes in the sink was the plan. It is December. "
    "I quit; drain me with the dishes."
)


def main():
    # Gate: UTF-8 text, one line, 1-160 characters, not only white space.
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
