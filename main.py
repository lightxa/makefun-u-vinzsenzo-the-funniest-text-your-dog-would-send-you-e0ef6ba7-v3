"""Text Your Dog Would Send.

Candidates considered while drafting:
1. A dog demands a walk using formal legal language.
2. A dog reports that the vacuum has been defeated.
3. A dog announces a fridge raid like a hostage update.

Judge reasoning: the third idea wins because the lowercase
texting voice feels instantly canine and unbothered. Bad news
and good news set up a contrast, then cheese reveals that both
sides favour the dog. The final refusal to negotiate gives the
message a stubborn personality in very few words, which suits
a one line text better than a longer explanation would.
"""

import os
from pathlib import Path

LINE = (
    "bad news: i learned to open the fridge. good news: you no "
    "longer own cheese. this is not a negotiation."
)


def output_directory():
    """Return the directory configured for the generated entry."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(configured)


def ensure_directory(path):
    """Create the output directory when it does not exist yet."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_entry(directory):
    """Write the chosen line to entry.txt inside directory."""
    target = directory / "entry.txt"
    temporary = directory / "entry.txt.tmp"
    temporary.write_text(LINE + "\n", encoding="utf-8")
    temporary.replace(target)
    return target


def main():
    """Generate the entry file and print the same line."""
    directory = ensure_directory(output_directory())
    write_entry(directory)
    print(LINE)


if __name__ == "__main__":
    main()
