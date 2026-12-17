"""Storyboard sheet (PNG): one frame per scene from the finished video (late in each scene, after its reveal),
with the scene's time and narration. Run after build_all.sh --render."""
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

from timeline import CUES, SCENES

ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(ROOT)
VIDEO = os.path.join(EP, "video", "brain-stroop-shorts.mp4")
FONT = os.path.join(EP, "hf", "assets", "fonts", "DoHyeon-Regular.ttf")
INTRO = 1.5
NAMES = {"hook": "도전", "sq": "연습 ① 색깔 네모", "match": "연습 ② 글자 = 색", "test": "실전", "slow": "스트룹 효과",
         "why": "왜 느려질까", "use": "주의력 검사", "final": "마지막 도전", "end": "마무리"}


def frame(t, path):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", VIDEO, "-frames:v", "1",
                    "-vf", "scale=270:480", path], check=True)
    return Image.open(path).convert("RGB")


def wrap(draw, text, font, width):
    lines, cur = [], ""
    for ch in text:
        if draw.textlength(cur + ch, font=font) > width:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    return lines + [cur]


def main():
    cols, cw, ch = 4, 560, 520
    rows = (len(SCENES) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw + 40, rows * ch + 140), "#16181c")
    d = ImageDraw.Draw(sheet)
    big, small = ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 22)
    d.text((30, 30), "이 글자 무슨 색이에요? 10초 뇌 테스트 - 뇌의 비밀 2화 콘티", font=big, fill="#ffffff")
    d.text((30, 85), "58초 (+ 썸네일 1.5초) / 1080x1920 / HyperFrames 그래픽 + earshot 효과음 / 내레이션 ko-KR-Chirp3-HD-Charon",
           font=small, fill="#f2c14e")
    tmp = os.path.join(ROOT, "_sb.png")
    for i, (sid, (s, e)) in enumerate(SCENES.items()):
        x, y = 20 + (i % cols) * cw, 130 + (i // cols) * ch
        d.rounded_rectangle((x, y, x + cw - 20, y + ch - 20), 12, fill="#22252b", outline="#3a3f48", width=3)
        sheet.paste(frame(INTRO + e - 0.4, tmp), (x + 12, y + 12))
        d.text((x + 296, y + 14), f"{sid} | {NAMES[sid]}", font=ImageFont.truetype(FONT, 28), fill="#ffffff")
        d.text((x + 296, y + 52), f"{s:.1f}~{e:.1f}초", font=small, fill="#f2c14e")
        text = " / ".join(t.replace("\n", " ") for cs, ce, t in CUES if s <= cs < e)
        ty = y + 90
        for line in wrap(d, text, small, 240)[:15]:
            d.text((x + 296, ty), line, font=small, fill="#dddddd")
            ty += 28
    os.remove(tmp)
    sheet.save(os.path.join(EP, "storyboard.png"))
    print("wrote storyboard.png")


if __name__ == "__main__":
    main()
