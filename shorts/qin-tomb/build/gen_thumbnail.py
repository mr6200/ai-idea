"""Shorts thumbnail (1080x1920): the S01 still (the burial mound under a red sky) with the title."""
import os
import subprocess

from PIL import Image

from gen_scenes import GOLD, RED, head, pill, shade, svg
from prep_footage import still

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")

# title chosen by the user before the thumbnail was made: 「중국이 진시황릉을 열지 않는 이유」
# the mound sits in the upper half of the still, so the title goes on the dark forest below it
body = (
    shade()
    + head("중국이 진시황릉을", 540, 1250, 112)
    + head("열지 않는 이유", 540, 1420, 124, GOLD)
    + pill("2,200년째 닫힌 무덤", 540, 1570, 54, RED, "#ffffff")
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
