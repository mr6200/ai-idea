"""Shorts thumbnail (1080x1920): the S01 still (Vesuvius erupting behind a Pompeii street) with the title."""
import os
import subprocess

from PIL import Image

from gen_scenes import GOLD, RED, head, pill, shade, svg
from prep_footage import still

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")

# title chosen by the user before the thumbnail was made: 「폼페이의 엄마와 아이, DNA의 반전」
body = (
    shade()
    + head("폼페이의", 540, 350, 130)
    + head("엄마와 아이", 540, 530, 166, GOLD)
    + pill("DNA의 반전", 540, 680, 84, RED, "#ffffff")
)


def main():
    os.makedirs(OUT, exist_ok=True)
    src = os.path.join(OUT, "thumbnail.svg")
    with open(src, "w") as f:
        f.write(svg(body))
    for ext in ("vectorcraft", "png"):
        subprocess.run(["vectorcraft-cli", "convert", src, os.path.join(OUT, f"thumbnail.{ext}")],
                       check=True, capture_output=True)
    png = os.path.join(OUT, "thumbnail.png")
    Image.alpha_composite(still("S01"), Image.open(png).convert("RGBA")).convert("RGB").save(png)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
