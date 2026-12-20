"""Write the one-line text a dog sends its owner.

The owner dragged a tree indoors and lit it. The dog peed on
it, because a tree is a tree, and it followed the only rule
trees have ever had.
"""

import os

TEXT = (
    "You dragged a tree indoors, put 200 lights on it, then "
    "acted shocked when I peed on it. I followed the only "
    "rule trees have ever had."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-160 characters, one line only.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith("ever had.")
    # Judge brief: concrete dog mischief, owner ritual absurdity,
    # digit anchor, norm-obeyed reframe as the last word.
    for token in ("dragged a tree indoors", "200 lights",
                  "peed on it", "only rule trees have ever had"):
        assert token in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
