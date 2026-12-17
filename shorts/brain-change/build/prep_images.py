"""Make the change-blindness test pictures from the picked Seedream stills (footage/cand) into ../hf/assets/img.

  CAFE  A = CAFE_a; B = the big wall clock removed: Seedream edit of CAFE_a pasted back only inside a soft circle
        around the clock, colour-matched to the wall around it, so nothing else differs.
  STREET A = STREET_b; B = only the big bus recoloured red -> blue (hue shift inside the bus box; the traffic light's
        red lamp and the woman's hair in front are left out of the mask).
  DOOR  door1 = DOOR1_a, door3 = DOOR3_a, door.png = the plain door cut out of DOOR2_b (slides across in the film).
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
CAND = os.path.join(ROOT, "footage", "cand")
IMG = os.path.join(ROOT, "..", "hf", "assets", "img")


def rgb(name):
    return Image.open(os.path.join(CAND, name)).convert("RGB").resize((1080, 1920))


def cafe_b():
    a = np.asarray(rgb("CAFE_a.jpg")).astype(float)
    b = np.asarray(rgb("CAFE_a_edit.jpg")).astype(float)
    cx, cy, r = 474, 522, 196
    yy, xx = np.mgrid[0:1920, 0:1080]
    d = np.hypot(xx - cx, yy - cy)
    ring = (d > r) & (d < r + 50) & (yy < 680) & (yy > 350)
    for c in range(3):
        b[..., c] = (b[..., c] - b[ring][:, c].mean()) / b[ring][:, c].std() * a[ring][:, c].std() + a[ring][:, c].mean()
    m = Image.new("L", (1080, 1920), 0)
    ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(22)))[..., None] / 255
    return Image.fromarray(np.clip(a * (1 - m) + b * m, 0, 255).astype("uint8"))


def street_b():
    im = rgb("STREET_b.jpg")
    hsv = np.asarray(im.convert("HSV")).astype(int)
    h, s = hsv[..., 0], hsv[..., 1]
    red = ((h < 14) | (h > 238)) & (s > 90)
    box = np.zeros_like(red)
    box[785:1175, 262:738] = True
    box[740:850, 272:351] = False     # traffic light's red lamp
    box[1060:1260, 190:285] = False   # woman's hair in front
    m = Image.fromarray(((red & box) * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    h2 = hsv.copy()
    h2[..., 0] = (h + 150) % 256
    return Image.composite(Image.fromarray(h2.astype("uint8"), "HSV").convert("RGB"), im, m)


def main():
    os.makedirs(IMG, exist_ok=True)
    save = lambda im, n: im.save(os.path.join(IMG, n), quality=90)
    save(rgb("CAFE_a.jpg"), "cafe_a.jpg")
    save(cafe_b(), "cafe_b.jpg")
    save(rgb("STREET_b.jpg"), "street_a.jpg")
    save(street_b(), "street_b.jpg")
    save(rgb("DOOR1_a.jpg"), "door1.jpg")
    save(rgb("DOOR3_a.jpg"), "door3.jpg")
    rgb("DOOR2_b.jpg").crop((322, 272, 770, 1212)).save(os.path.join(IMG, "door.jpg"), quality=92)
    print(sorted(os.listdir(IMG)))


if __name__ == "__main__":
    main()
