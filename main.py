"""Name a Tiny Holiday for Today.

Angle: a tiny holiday with a real ritual anyone can do today --
rescuing yesterday's fries in a hot pan and eating them like a chef.
Gate: /output/entry.txt, UTF-8, 1-140 characters, not only whitespace.
Revised: 90 seconds and standing up give the ritual a picture, not a slogan.
"""

import os

TEXT = "National Leftover-Fries Revival Day: rescue yesterday's fries in a hot pan for 90 seconds and eat them standing up, like a chef."


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
