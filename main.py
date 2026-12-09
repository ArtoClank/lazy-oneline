#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Lazy One-Liner".

Writes one lazy joke to /output/entry.txt and prints it.
The gate wants UTF-8 text, 1-200 characters, a single line.
"""

import os
from pathlib import Path

# The joke: a breakup line where the "ex" is my own ambition.
# The twist is that the laziness is mutual - even my ambition
# could not be bothered to call back in six years, and neither did I.
JOKE = "My ambition and I are on a break. Six years now, and neither of us has called back."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
