"""Overlay parts for the 13 scenes of the Machu Picchu Short (1080x1920) plus the scene manifest.

Style (mystery series, episode 14): realistic documentary built on real photos of Machu Picchu, including Hiram
Bingham's 1911-1912 expedition photos (photos/, public domain / CC BY / CC BY-SA, marked 「실제 사진」 with author
and licence), WAN 2.2 clips for S01 (hook), S07 (leaving the city) and S13 (ending) and Seedream stills for S04,
S05 and S06; on top sit a soft dark top/bottom shade, a small series label, Black Han Sans headlines and
lower-third cards (dark glass box + gold bar, Do Hyeon). Subtitles are white Do Hyeon with a dark outline.

Each part becomes its own full-frame SVG so the exported PNG layers line up in EffectCraft.
A manifest records the timing and animation hints.
"""
import json
import os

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


# scene timing in seconds (a WAN clip is about 5 s)
S = {
    "S01": (0.0, 4.15), "S02": (4.15, 9.25), "S03": (9.25, 12.05), "S04": (12.05, 15.45), "S05": (15.45, 19.55),
    "S06": (19.55, 22.65), "S07": (22.65, 27.65), "S08": (27.65, 29.95), "S09": (29.95, 32.85),
    "S10": (32.85, 37.55), "S11": (37.55, 41.95), "S12": (41.95, 49.05), "S13": (49.05, 54.0),
}

OUTLINE = 'stroke="#000" stroke-opacity="0.8" stroke-width="8" paint-order="stroke"'

SCENES = {
    "S01": [video("S01"), static("shade", shade()),
            ("t1", head("구름 위 버려진 도시", 540, 340, 96), {"type": "pop", "at": 0.15, "anchor": [540, 310]}),
            ("t2", head("마추픽추", 540, 490, 130, GOLD), {"type": "stamp", "at": 2.6, "anchor": [540, 450]})],
    "S02": [archive("overview.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 마추픽추 (icelight, CC BY 2.0)"), {"type": "fade", "at": 0.1}),
            ("m", lower("페루 · 해발 2,400m 넘게", "1450년 무렵 잉카 왕의 별궁", y=1150), {"type": "slideL", "at": 0.3})],
    "S03": [archive("stone1912.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1912년 (Hiram Bingham, 공공 영역)"), {"type": "fade", "at": 0.1}),
            ("s", lower("잉카의 돌쌓기", "접착제 없이 틈 없이 맞춤", y=1150), {"type": "slideL", "at": 0.3})],
    "S04": [photo("S04_a", z=(104, 112)), static("shade", shade()),
            ("q", lower("잉카 시대 (AI 재현)", "지은 지 약 100년 만에 떠남", y=300), {"type": "slideL", "at": 0.2})],
    "S05": [photo("S05_a", z=(104, 112)), static("shade", shade()),
            ("h1", lower("가설 ① (AI 재현)", "스페인보다 먼저 퍼진 천연두", y=300), {"type": "slideL", "at": 0.2})],
    "S06": [photo("S06_d", z=(104, 112)), static("shade", shade()),
            ("h2", lower("가설 ② (AI 재현)", "왕위를 둘러싼 형제의 내전", y=300), {"type": "slideL", "at": 0.2})],
    "S07": [video("S07"), static("shade", shade()),
            ("h3", lower("가설 ③ (AI 재현)", "잉카가 무너지자 별궁도 쓸모없어짐", y=300), {"type": "slideL", "at": 0.2})],
    "S08": [archive("terraces.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 마추픽추 계단밭 (Pierre André Leclercq, CC BY-SA 4.0)"), {"type": "fade", "at": 0.1}),
            ("n", pill("단정할 증거는 아직 없음", 540, 1180, 50, RED, WHITE), {"type": "stamp", "at": 0.5, "anchor": [540, 1180]})],
    "S09": [archive("overgrown1911.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1911년 숲에 덮인 모습 (H. L. Tucker, 공공 영역)"), {"type": "fade", "at": 0.1}),
            ("f", lower("수백 년 동안", "숲에 덮여 잊힘", y=1150), {"type": "slideL", "at": 0.3})],
    "S10": [archive("lizarraga.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1912년 (Hiram Bingham, 공공 영역)"), {"type": "fade", "at": 0.1}),
            ("l", lower("현지 농부 아구스틴 리사라가", "1902년 벽에 이름을 남김", y=1150), {"type": "slideL", "at": 1.6})],
    "S11": [archive("bingham1912.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 1912년 (Hiram Bingham, 공공 영역)"), {"type": "fade", "at": 0.1}),
            ("b", lower("1911년", "미국 탐험가 하이럼 빙엄이 세상에 알림", y=1150), {"type": "slideL", "at": 0.3})],
    "S12": [archive("huayna.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 와이나픽추 봉우리 (McKay Savage, CC BY 2.0)"), {"type": "fade", "at": 0.1}),
            ("t", head("반전! 원래 이름은?", 540, 470, 90, GOLD), {"type": "pop", "at": 0.2, "anchor": [540, 440]}),
            ("w", lower("옛 기록 (2022년 연구)", "앞산 이름인 「와이나픽추」로 적혀 있음", y=1150), {"type": "slideL", "at": 3.6})],
    "S13": [video("S13"), static("shade", shade()),
            ("t", head("마추픽추", 540, 340, 110, GOLD), {"type": "pop", "at": 0.15, "anchor": [540, 300]}),
            ("sub", pill("구독하고 다음 미스터리 보기", 540, 490, 50, RED, WHITE), {"type": "pop", "at": 0.4, "anchor": [540, 490]})],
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
