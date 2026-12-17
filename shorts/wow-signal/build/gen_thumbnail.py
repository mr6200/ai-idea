"""Shorts thumbnail (1080x1920): the S01 still (the Big Ear telescope under the Milky Way) with the title."""
import os
import subprocess

from PIL import Image

from gen_scenes import GOLD, RED, head, pill, shade, svg
from prep_footage import still

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")

# title chosen by the user before the thumbnail was made: 「우주에서 딱 한 번 온 신호」
# the telescope stands in the middle of the still, so the title goes on the sky above it
body = (
    shade()
    + head("우주에서", 540, 330, 130)
    + head("딱 한 번 온 신호", 540, 500, 120, GOLD)
    + pill("1977년 · 단 72초 · Wow!", 540, 650, 54, RED, "#ffffff")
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
