#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes exactly one vivid sentence (<=180 characters) to /output/entry.txt
and prints the same line to stdout.
"""

import os

ENTRY = (
    "Crack a jammy 6½-minute egg over the noodles and let its "
    "golden yolk swirl into the steaming, chili-flecked broth, turning "
    "salty steam into a silky, restaurant-rich bowl."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
