#!/usr/bin/env python3
"""What an empty coffee cup would text you at 3 PM.

Writes one witty, mug-voiced text message (160 characters or fewer)
to entry.txt inside $MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os
from pathlib import Path

# The mug's 3 PM plea: lowercase text-speak, a mug-specific image of
# emptiness (a coffee ring and regrets), then escalating office threats.
TEXT = (
    "hey. it's your mug. 3pm and i'm down to a coffee ring and regrets — "
    "refill me before i cc your boss and start dating the water cooler."
)


def main() -> None:
    assert len(TEXT) <= 160, f"text is {len(TEXT)} characters, over the 160 limit"
    assert "\n" not in TEXT, "text must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
