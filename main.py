"""One-line office joke: the fire drill headcount."""

import os

JOKE = (
    "At the fire drill my manager counted 23 heads in a team of 22, "
    "sent us back inside to rescue the extra person, and HR has now "
    "added him to the org chart."
)


def main() -> None:
    # The gate reads exactly this file: UTF-8, 1-200 characters, one line.
    assert 1 <= len(JOKE) <= 200 and "\n" not in JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
