"""Phone Dies at 1%: one-line joke entry.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt.

Deterministic: no network, no randomness, no input files, same bytes
on every run. Python 3 standard library only.
"""
from pathlib import Path

JOKE = (
    "My phone died at 1% right after I texted 'don't worry, "
    "I've got plenty of battery left' \u2014 killed by its own fact-check."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
