"""Overlay parts for the 13 scenes of the Pompeii Short (1080x1920) plus the scene manifest.

Style (mystery series, episode 16): realistic documentary with real photos of the plaster casts (photos/: Giorgio
Sommer about 1875, CC0; CC BY / CC BY-SA photos), WAN 2.2 clips for S01 (hook), S05 (the ash surge) and S13
(ending), Seedream stills for the rest and a drawn cross-section in S06 (how a cast is made);
on top sit a soft dark top/bottom shade, a small series label, Black Han Sans headlines and
lower-third cards (dark glass box + gold bar, Do Hyeon). Subtitles are white Do Hyeon with a dark outline.

Each part becomes its own full-frame SVG so the exported PNG layers line up in EffectCraft.
A manifest records the timing and animation hints.
"""
import json
import os

from timeline import CUES, scenes_times

W, H = 1080, 1920
OUT = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(OUT, "svg")
LABEL = "세계의 미스터리"  # no episode number on screen (user rule)

HEAD = "Black Han Sans"
FONT = "Do Hyeon"  # notes, cards and subtitles

WHITE, GREY = "#ffffff", "#d9d9d9"
GOLD, RED, TEAL = "#f2c14e", "#e4572e", "#5ec2b7"
INK = "#111111"


def text_width(s, size):
    w = 0.0
    for ch in s:
        if ord(ch) > 0x2E80:
            w += size * 0.92
        elif ch == " ":
            w += size * 0.3
        else:
            w += size * 0.56
    return w


def text(s, x, y, size, fill=WHITE, anchor="middle", font=FONT, extra=""):
    assert text_width(s, size) < 1000, f"text too wide: {s}"
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{s}</text>')


def head(s, x, y, size, fill=WHITE, anchor="middle"):
    """Headline: Black Han Sans with a soft dark outline so it reads over moving footage."""
    return text(s, x, y, size, fill, anchor, HEAD,
                'stroke="#000" stroke-opacity="0.55" stroke-width="7" paint-order="stroke" stroke-linejoin="round"')


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect x="0" y="0" width="{W}" height="{H}" fill="#000000" fill-opacity="0"/>{body}</svg>')


def shade():
    """Dark gradient at the top (label, headline) and bottom (subtitles) of the footage."""
    return ('<defs><linearGradient id="top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.62"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
            '<linearGradient id="bot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
            '<stop offset="1" stop-color="#000" stop-opacity="0.78"/></linearGradient></defs>'
            f'<rect width="{W}" height="720" fill="url(#top)"/><rect y="1180" width="{W}" height="740" fill="url(#bot)"/>'
            + text(LABEL, 540, 200, 36, GOLD, extra='letter-spacing="6"'))


def lower(small, big, y=1210, w=None, big_fill=WHITE, size=54):
    """Lower-third card: dark glass box with a yellow bar, a small caption and a big line."""
    w = w or max(text_width(small, 34), text_width(big, size)) + 110
    x = 70
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="150" rx="12" fill="#000" fill-opacity="0.5"/>'
            f'<rect x="{x + 12}" y="{y + 14}" width="9" height="122" fill="{GOLD}"/>'
            + text(small, x + 44, y + 54, 34, GREY, "start")
            + text(big, x + 44, y + 122, size, big_fill, "start"))


def pill(s, cx, cy, size=48, fill=GOLD, fg=INK):
    w = text_width(s, size) + 70
    return (f'<rect x="{cx - w / 2:.0f}" y="{cy - size * 0.9:.0f}" width="{w:.0f}" height="{size * 1.8:.0f}" rx="{size * 0.9:.0f}" fill="{fill}"/>'
            + text(s, cx, cy + size * 0.35, size, fg))


def glass(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#000" fill-opacity="0.5"/>'


def video(*clips):
    """Bottom layer: the scene's documentary footage, prepared by prep_footage.py from these clips."""
    return ("video", "", {"type": "video", "clips": list(clips)})


def archive(src, z=(100, 106), pan=(0, 0)):
    """Bottom layer for a real archive image photos/<src> (public domain / CC BY / CC BY-SA, credited in
    script.md and the video description): shown whole over a blurred copy, with a very slow zoom."""
    return ("still", "", {"type": "kenburns", "src": "photos/" + src, "z": list(z), "pan": list(pan)})


def real_tag(s):
    """「실제 자료 · 연도」 tag that marks a real archive image apart from the AI scenes (shrinks to fit long
    author / licence credits)."""
    size = 36
    while text_width(s, size) > 900 and size > 24:
        size -= 1
    w = text_width(s, size) + 56
    return (f'<rect x="{540 - w / 2:.0f}" y="252" width="{w:.0f}" height="58" rx="29" fill="#000" fill-opacity="0.6" '
            f'stroke="{GOLD}" stroke-width="3"/>' + text(s, 540, 281 + size * 0.33, size, GOLD))


def photo(src, z=(104, 114), pan=(0, 0)):
    """Bottom layer for a non-video scene: Seedream still footage/cand/<src>.jpg moved by a slow Ken Burns
    camera (zoom z0 -> z1 %, drift pan px over the whole scene; dur is filled in from the scene length)."""
    return ("still", "", {"type": "kenburns", "src": src, "z": list(z), "pan": list(pan)})


def static(name, body):
    return (name, body, {"type": "none"})


# scene timing comes from the measured narration (timeline.py)
S = scenes_times()
C = [c[0] for c in CUES]


def at(sid, line, plus=0.0):
    """Seconds into scene sid at which narration line number `line` (0-based) starts, plus an offset."""
    return round(max(0.1, C[line] - S[sid][0] + plus), 2)


# a person lying on their side, knees bent, one arm in front of the face (drawn, not traced from a victim):
# (path, stroke width) limbs drawn twice, wide in the outline colour and again in the fill colour
LIMBS = [("M330 84 C390 66 450 72 520 92", 74), ("M520 96 L640 62 L742 122", 46), ("M530 108 L660 118 L790 132", 42),
         ("M742 122 L784 116", 26), ("M790 132 L826 120", 26), ("M344 78 L296 124 L232 128", 30), ("M326 82 L286 76", 34)]


def body(fill, stroke):
    out = ""
    for col, extra in ((stroke, 10), (fill, 0)):
        out += f'<g fill="none" stroke="{col}" stroke-linecap="round" stroke-linejoin="round">'
        out += "".join(f'<path d="{d}" stroke-width="{w + extra}"/>' for d, w in LIMBS)
        out += f'</g><ellipse cx="248" cy="70" rx="{42 + extra / 2}" ry="{34 + extra / 2}" fill="{col}"/>'
    return out


BONES = ('<g fill="none" stroke="#efe6d2" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
         '<ellipse cx="246" cy="69" rx="25" ry="20" fill="#efe6d2"/><circle cx="238" cy="64" r="4" stroke="#17130f"/>'
         '<path d="M284 76 C370 66 450 74 520 94 L640 62 L742 122 L784 116 M530 106 L660 118 L790 132 L826 120 '
         'M344 78 L296 124 L232 128 M352 62 L348 104 M378 60 L374 104 M404 60 L400 104 M430 62 L426 104"/></g>')


def step(y, no, label, fill, stroke, bones=False):
    """One row of the cross-section: an ash block with the body shape in it and a numbered caption."""
    b = body(fill, stroke) + (BONES if bones else "")
    return (f'<g transform="translate(40 {y})"><rect x="60" y="-14" width="880" height="190" rx="14" fill="#8d8a84"/>'
            f'<path d="M60 24 H940 M60 160 H940" stroke="#a7a39b" stroke-width="3" stroke-dasharray="26 14"/>'
            f'{b}'
            f'<rect x="60" y="176" width="880" height="66" rx="12" fill="#000" fill-opacity="0.72"/>'
            f'<circle cx="104" cy="209" r="25" fill="{GOLD}"/>' + text(str(no), 104, 221, 34, INK, font=HEAD)
            + text(label, 148, 223, 40, WHITE, "start") + '</g>')


SCENES = {
    "S01": [video("S01"), static("shade", shade()),
            ("t1", head("화산재 속에서 나온", 540, 340, 100), {"type": "pop", "at": 0.15, "anchor": [540, 310]}),
            ("t2", head("사람 모양", 540, 500, 150, GOLD), {"type": "stamp", "at": 1.5, "anchor": [540, 450]})],
    "S02": [archive("sommer.jpg", z=(100, 112)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1875년 무렵 (Giorgio Sommer, CC0)"), {"type": "fade", "at": 0.1}),
            ("n", pill("돌이 된 시신이 아니다!", 540, 1220, 60, RED, WHITE), {"type": "stamp", "at": 0.9, "anchor": [540, 1220]})],
    "S03": [photo("S03_d"), static("shade", shade()),
            ("b", lower("베수비오 화산 (AI 재현)", "서기 79년, 폼페이", y=1210), {"type": "slideL", "at": 0.2})],
    "S04": [photo("S04_d"), static("shade", shade()),
            ("t", head("약 18시간", 540, 450, 150, GOLD), {"type": "stamp", "at": 0.9, "anchor": [540, 400]}),
            ("n", lower("쏟아지는 돌과 재 (AI 재현)", "많은 사람은 이때 탈출", y=1210), {"type": "slideL", "at": 2.0})],
    "S05": [video("S05"), static("shade", shade()),
            ("n", lower("남은 사람들을 덮친 것 (AI 재현)", "뜨거운 가스 + 화산재", y=1210, big_fill=GOLD), {"type": "slideL", "at": 0.9})],
    "S06": [photo("S06_crop", z=(102, 108)), static("shade", shade()),
            ("s1", step(330, 1, "재에 묻히고, 재가 굳음", "#c98f6b", "#5b3a28"), {"type": "wipeL", "at": 0.2, "dur": 0.6}),
            ("s2", step(640, 2, "몸은 사라지고 빈 공간과 뼈만", "#17130f", "#000", bones=True), {"type": "wipeL", "at": 1.7, "dur": 0.6}),
            ("s3", step(950, 3, "빈 공간에 석고를 부음 (1863년)", "#f6f3ea", "#ffffff"), {"type": "wipeL", "at": at("S06", 6, 1.9), "dur": 0.9})],
    "S07": [archive("garden.jpg", z=(100, 110)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 2000년 (Lancevortex, CC BY-SA 3.0)"), {"type": "fade", "at": 0.1}),
            ("n", lower("도망자의 정원에서 나온 석고상", "마지막 순간의 모습", y=1230), {"type": "slideL", "at": 1.5})],
    "S08": [archive("man.jpg", z=(100, 110)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 2023년 (Tracey Hind, CC BY-SA 2.0)"), {"type": "fade", "at": 0.1}),
            ("a", head("희생자 1,000명 넘게 발견", 540, 440, 72), {"type": "pop", "at": 0.4, "anchor": [540, 410]}),
            ("b", pill("석고상으로 남은 104명", 540, 1200, 62, GOLD), {"type": "stamp", "at": 2.0, "anchor": [540, 1200]})],
    "S09": [photo("S10_crop"), static("shade", shade()),
            ("t", head("엄마와 아이?", 540, 460, 130, GOLD), {"type": "pop", "at": 2.4, "anchor": [540, 420]}),
            ("n", lower("금팔찌를 찬 희생자 (AI 이미지)", "무릎 위에는 어린아이", y=1210), {"type": "slideL", "at": 0.7})],
    "S10": [photo("S11_d"), static("shade", shade()),
            ("t", head("2024년 DNA 검사", 540, 450, 104, GOLD), {"type": "stamp", "at": 1.0, "anchor": [540, 410]}),
            ("n", lower("고대 DNA 연구 (AI 재현)", "석고 속에 남은 뼈를 분석", y=1210), {"type": "slideL", "at": 1.6})],
    "S11": [archive("victim.jpg", z=(100, 110)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 다른 희생자의 석고상 (Kleuske, CC BY 3.0)"), {"type": "fade", "at": 0.1}),
            ("a", pill("① 어른은 남자", 540, 1080, 66, RED, WHITE), {"type": "stamp", "at": 0.4, "anchor": [540, 1080]}),
            ("b", pill("② 아이와 핏줄이 아님", 540, 1230, 66, RED, WHITE), {"type": "stamp", "at": 1.3, "anchor": [540, 1230]})],
    "S12": [archive("macellum.jpg", z=(100, 110)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1982년 (Dave Cooper, CC BY-SA 4.0)"), {"type": "fade", "at": 0.1}),
            ("n", lower("있는 그대로가 아닌 석고상도 많다", "옛 복원 때 모양을 손봄", y=1210), {"type": "slideL", "at": 0.5})],
    "S13": [video("S13"), static("shade", shade()),
            ("t", head("둘은 어떤 사이였을까?", 540, 370, 92, GOLD), {"type": "pop", "at": 0.2, "anchor": [540, 340]}),
            ("sub", pill("구독하고 다음 미스터리 보기", 540, 520, 50, RED, WHITE), {"type": "pop", "at": at("S13", 14, 0.3), "anchor": [540, 520]})],
}


def main():
    manifest = []
    for sid, parts in SCENES.items():
        start, end = S[sid]
        d = os.path.join(SVG, sid)
        os.makedirs(d, exist_ok=True)
        full = ""
        entry = {"id": sid, "start": start, "end": end, "parts": []}
        for name, body, anim in parts:
            if anim["type"] == "kenburns":
                anim = dict(anim, dur=round(end - start + 0.2, 2))
            if anim["type"] not in ("video", "kenburns"):
                with open(os.path.join(d, f"{name}.svg"), "w") as f:
                    f.write(svg(body))
                full += body
            entry["parts"].append({"name": name, "anim": anim})
        with open(os.path.join(d, "_full.svg"), "w") as f:
            f.write(svg(full))
        manifest.append(entry)
    with open(os.path.join(OUT, "manifest_scenes.json"), "w") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    print(len(manifest), "scenes")


if __name__ == "__main__":
    main()
