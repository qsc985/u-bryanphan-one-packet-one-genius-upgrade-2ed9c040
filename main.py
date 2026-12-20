#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one sentence (at most 180 characters) naming the single best
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl, to entry.txt in the output directory.
"""

import os

# The hero upgrade is miso butter: one knob, no extra pan. Butter gives
# the packet broth body and gloss; miso adds fermented, savoury depth.
SENTENCE = (
    "Swirl a knob of miso butter through the steaming broth and thin, "
    "salty soup turns silky and deeply savoury, golden droplets "
    "clinging to every springy, slurpable strand."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
