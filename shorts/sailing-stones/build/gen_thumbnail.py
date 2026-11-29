"""Shorts thumbnail (1080x1920): the S01 still (a lone rock and its trail on the dry lake bed) with the title."""
import os
import subprocess

from PIL import Image

from gen_scenes import GOLD, RED, head, pill, shade, svg
from prep_footage import still

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")

# title chosen by the user before the thumbnail was made: 「사막에서 혼자 움직이는 돌의 정체」
# the rock sits in the lower half of the still, so the title goes on the sky above it
body = (
    shade()
    + head("사막에서 혼자", 540, 400, 124)
    + head("움직이는 돌의 정체", 540, 570, 116, GOLD)
    + pill("60년 수수께끼 · 데스밸리", 540, 730, 54, RED, "#ffffff")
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
