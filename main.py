import os
from pathlib import Path

LINE = (
    "2 stars: He bought me a bed shaped like a tiny sofa, then sits in it "
    "to tie his shoes. I renew anyway: those shoes smell like every park "
    "we've ever conquered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
