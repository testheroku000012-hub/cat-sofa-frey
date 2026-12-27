"""Cat Sofa entry: copy the bundled illustration to /output/entry.png.

The picture shows a grey cat sitting upright inside an empty picture
frame propped on the floor beside a mustard-yellow sofa, wearing a
perfectly innocent expression while the sofa behind it is slashed,
bursting with stuffing, and dented in the shape of a cat.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
OUTPUT_IMAGE = Path("/output/entry.png")


MAX_BYTES = 1_048_576  # sealed gate limit: at most 1 MiB


def main() -> None:
    size = SOURCE_IMAGE.stat().st_size
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    OUTPUT_IMAGE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_IMAGE)
    print(f"wrote {OUTPUT_IMAGE} ({size} bytes)")


if __name__ == "__main__":
    main()
