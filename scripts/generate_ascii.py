"""Convert a square crop of a portrait image to ASCII for the hero card."""
import argparse
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, nargs="?", default=ROOT / "assets/portrait.png")
    args = parser.parse_args()
    with Image.open(args.image) as photo:
        photo = ImageOps.exif_transpose(photo).convert("RGBA")
        matte = Image.new("RGBA", photo.size, "#faf6ea")
        matte.alpha_composite(photo)
        portrait = ImageOps.fit(matte.convert("RGB"), (240, 240), method=Image.Resampling.LANCZOS)
    portrait.save(ROOT / "assets/portrait.png", optimize=True)
    pixels = ImageOps.autocontrast(portrait.convert("L"), cutoff=1).resize((68, 36), Image.Resampling.LANCZOS)
    ramp = "@%#*+=-:. "
    lines = ["".join(ramp[pixels.getpixel((x, y)) * (len(ramp) - 1) // 255]
                     for x in range(pixels.width)) for y in range(pixels.height)]
    (ROOT / "assets/portrait.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
