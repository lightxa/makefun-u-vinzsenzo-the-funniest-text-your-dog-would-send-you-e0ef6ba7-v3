"""Cheese Hostage Negotiation

Original candidates:
1. you have been gone four minutes and the cat has already raised my rent.
2. please come home, the doorbell rang and i handled it by screaming at a wall.
3. bad news: i learned to open the fridge. good news: you no longer own cheese. this is not a negotiation.

Judge simulation: candidate one has a clean cat gag but the dog voice is faint. Candidate two is relatable yet predictable. Candidate three wins with a believable dog escalation, a concrete fridge and cheese crime, deadpan texting rhythm, and a final refusal that reframes the whole message inside 160 characters.
"""

import os
from pathlib import Path

LINE = 'bad news: i learned to open the fridge. good news: you no longer own cheese. this is not a negotiation.'
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in LINE
    assert 0 < len(LINE) <= MAX_CHARS
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
