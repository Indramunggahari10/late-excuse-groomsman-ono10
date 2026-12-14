"""Write the entry: one single-sentence excuse for being late."""

import os

LINE = (
    "Sorry I'm late \u2014 I got caught behind a wedding procession, "
    "and now I'm legally somebody's groomsman."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.count(".") == 1 and text.endswith(".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
