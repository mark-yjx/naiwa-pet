"""Build the Naiwa Pets v2 sprite sheet from its 73 editable PNG frames."""

import argparse
from pathlib import Path
from tempfile import NamedTemporaryFile

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CELL_WIDTH = 192
CELL_HEIGHT = 208
COLUMNS = 8
ROWS = 11
STANDARD_STATES = (
    ("idle", 6),
    ("running-right", 8),
    ("running-left", 8),
    ("waving", 4),
    ("jumping", 5),
    ("failed", 8),
    ("waiting", 6),
    ("running", 6),
    ("review", 6),
)
LOOK_ANGLES = (
    "000", "022.5", "045", "067.5", "090", "112.5", "135", "157.5",
    "180", "202.5", "225", "247.5", "270", "292.5", "315", "337.5",
)


def frame_layout():
    for row, (state, count) in enumerate(STANDARD_STATES):
        for column in range(count):
            yield Path(state, f"{column:02d}.png"), column, row
    for index, angle in enumerate(LOOK_ANGLES):
        yield Path("look", f"{angle}.png"), index % COLUMNS, 9 + index // COLUMNS


def build(frames, output):
    sheet = Image.new("RGBA", (COLUMNS * CELL_WIDTH, ROWS * CELL_HEIGHT))
    for relative, column, row in frame_layout():
        path = frames / relative
        with Image.open(path) as source:
            if source.size != (CELL_WIDTH, CELL_HEIGHT):
                raise ValueError(f"{path} must be {CELL_WIDTH} x {CELL_HEIGHT} pixels")
            frame = source.convert("RGBA")
        minimum, maximum = frame.getchannel("A").getextrema()
        if minimum != 0 or maximum == 0:
            raise ValueError(f"{path} needs a visible character on transparent padding")
        sheet.paste(frame, (column * CELL_WIDTH, row * CELL_HEIGHT))

    output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=output.parent, prefix=".naiwa-", suffix=".png", delete=False) as temp:
        staged = Path(temp.name)
    try:
        sheet.save(staged, format="PNG", optimize=True)
        if staged.stat().st_size > 20 * 1024 * 1024:
            raise ValueError("The encoded sheet exceeds the Pets 20 MiB size limit")
        staged.replace(output)
    finally:
        staged.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", type=Path, default=PROJECT_ROOT / "frames")
    parser.add_argument("--output", type=Path, default=PROJECT_ROOT / "build" / "spritesheet.png")
    args = parser.parse_args()
    try:
        build(args.frames, args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
