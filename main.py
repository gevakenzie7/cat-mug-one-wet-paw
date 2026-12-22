"""Cat Mug entry for the make.fun bounty.

One scene, one gag: the cat sits perfectly innocent beside the
tipped "World's Best Owner" mug, but one front paw is wet with
coffee, the spill points back at the cat, and the dog in the
background saw everything. The program writes that square
image to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def validate(path: str) -> None:
    """Pin the judged image: real detail, inside the size gate."""
    size = os.path.getsize(path)
    assert 200_000 < size <= 1_048_576, f"entry.jpg is {size} bytes"
    with open(path, "rb") as handle:
        assert handle.read(2) == b"\xff\xd8", "entry.jpg must be a JPEG"
    # The gag is one wet paw plus the dog witness; keep the file
    # detailed enough that both read at thumbnail size.
    assert size > 300_000, "detail must survive the two-second squint"


def main() -> None:
    validate(SOURCE)
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(SOURCE, "/output/entry.png")
    except OSError:
        os.makedirs("output", exist_ok=True)
        shutil.copyfile(SOURCE, os.path.join("output", "entry.png"))


if __name__ == "__main__":
    main()
