
"""Generate a high-resolution ASCII portrait for the GitHub hero card."""

import argparse
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)

    parser.add_argument(
        "image",
        type=Path,
        nargs="?",
        default=ROOT / "assets/portrait.png",
    )

    args = parser.parse_args()

    with Image.open(args.image) as photo:
        photo = ImageOps.exif_transpose(photo).convert("RGBA")

        matte = Image.new("RGBA", photo.size, "#ffffff")
        matte.alpha_composite(photo)

        portrait = ImageOps.fit(
            matte.convert("RGB"),
            (720, 720),
            method=Image.Resampling.LANCZOS,
        )

    portrait.save(
        ROOT / "assets/portrait.png",
        optimize=True,
    )

    pixels = ImageOps.autocontrast(
        portrait.convert("L"),
        cutoff=1,
    ).resize(
        (180, 96),
        Image.Resampling.LANCZOS,
    )

    pixels = pixels.point(
        lambda value: 255 if value >= 230 else int(value * 0.85)
    )

    ramp = "@%#*+=-:. "

    lines = [
        "".join(
            ramp[pixels.getpixel((x, y)) * (len(ramp) - 1) // 255]
            for x in range(pixels.width)
        )
        for y in range(pixels.height)
    ]

    (ROOT / "assets/portrait.txt").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )

    print("High-resolution ASCII portrait generated successfully.")
    print("Image resolution: 720 x 720")
    print("ASCII resolution: 180 x 96")
    print("Total character positions: 17,280")
