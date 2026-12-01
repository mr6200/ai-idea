"""Shorts thumbnail (1080x1920): the S01 still (the stone city on its ridge above the clouds) with the title."""
import os
import subprocess

from PIL import Image

from gen_scenes import GOLD, RED, head, pill, shade, svg
from prep_footage import still

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")

# title chosen by the user before the thumbnail was made: 「잉카는 왜 마추픽추를 버렸을까?」
# the city sits in the lower half of the still, so the title goes on the sky above it
body = (
    shade()
    + head("잉카는 왜", 540, 340, 124)
    + head("마추픽추를 버렸을까?", 540, 500, 104, GOLD)
    + pill("지은 지 약 100년 만에 텅 빈 도시", 540, 650, 50, RED, "#ffffff")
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
