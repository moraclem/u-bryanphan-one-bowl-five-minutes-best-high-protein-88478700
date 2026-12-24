#!/usr/bin/env python3
"""Write the one-line high-protein snack bowl recipe to /output/entry.txt."""

import os

LINE = (
    "2-minute nacho bowl: microwave 1 cup black beans, corn and salsa; "
    "stir in cheese, top with Greek yogurt, crushed chips, lime and "
    "hot sauce — creamy, crunchy, 29g protein."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
