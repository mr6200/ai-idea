"""Overlay parts for the 13 scenes of the Death Valley sailing stones Short (1080x1920) plus the scene manifest.

Style (mystery series, episode 12): realistic documentary built on real photos of Racetrack Playa (photos/, public
domain / CC BY / CC BY-SA, incl. the 2013 observation photo and figures of Norris et al. 2014, marked 「실제 사진」
with author and licence), WAN 2.2 clips for S01 (hook), S08 (ice pushing a rock) and S13 (ending) and Seedream
stills for S05 and S07; on top sit a soft dark top/bottom shade, a small series label, Black Han Sans headlines
and lower-third cards (dark glass box + gold bar, Do Hyeon). Subtitles are white Do Hyeon with a dark outline.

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
    "S01": (0.0, 5.25), "S02": (5.25, 8.65), "S03": (8.65, 12.25), "S04": (12.25, 15.65), "S05": (15.65, 22.25),
    "S06": (22.25, 29.55), "S07": (29.55, 33.75), "S08": (33.75, 37.85), "S09": (37.85, 41.45),
    "S10": (41.45, 44.95), "S11": (44.95, 48.35), "S12": (48.35, 51.55), "S13": (51.55, 57.0),
}

OUTLINE = 'stroke="#000" stroke-opacity="0.8" stroke-width="8" paint-order="stroke"'

SCENES = {
    "S01": [video("S01"), static("shade", shade()),
            ("t1", head("혼자 움직이는 돌", 540, 340, 100), {"type": "pop", "at": 0.15, "anchor": [540, 310]}),
            ("t2", head("데스밸리", 540, 490, 124, GOLD), {"type": "stamp", "at": 2.9, "anchor": [540, 450]})],
    "S02": [archive("trail.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 레이스트랙 플라야 (Lgcharlot, CC BY-SA 4.0)"), {"type": "fade", "at": 0.1}),
            ("t", lower("돌이 지나간 자국", "길이 수백 미터", y=1150), {"type": "slideL", "at": 0.3})],
    "S03": [archive("bigrock.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 미국 국립공원관리청 (공공 영역)"), {"type": "fade", "at": 0.1}),
            ("w", lower("큰 돌은 300kg 넘게", "움직이는 걸 본 사람은 없음", y=1150), {"type": "slideL", "at": 0.3})],
    "S04": [archive("curves.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 휘어진 자국 (John Fowler, CC BY 2.0)"), {"type": "fade", "at": 0.1}),
            ("c", lower("자국의 모양", "휘어지고 · 꺾이고 · 나란히", y=1150), {"type": "slideL", "at": 0.3})],
    "S05": [photo("S05_a", z=(104, 112)), static("shade", shade()),
            ("q", lower("60년 넘게 나온 주장 (AI 재현)", "바람 · 진흙 · 자기장 · 외계인?", y=300), {"type": "slideL", "at": 0.2})],
    "S06": [archive("moment.jpg", z=(100, 110)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 2013년 12월 20일 (Norris 외, CC BY)"), {"type": "fade", "at": 0.1}),
            ("gps", lower("2011년 · 돌에 GPS + 카메라", "2013년 12월, 움직이는 순간 포착", y=1150), {"type": "slideL", "at": 0.3})],
    "S07": [photo("S11_b", z=(104, 112)), static("shade", shade()),
            ("t", head("비밀은 얇은 얼음", 540, 470, 96, GOLD), {"type": "pop", "at": 0.2, "anchor": [540, 440]}),
            ("w", lower("겨울비로 생긴 얕은 물 (AI 재현)", "밤새 얇게 얼어붙음", y=1150), {"type": "slideL", "at": 1.6})],
    "S08": [video("S08"), static("shade", shade()),
            ("p", lower("낮에 깨진 얼음판 (AI 재현)", "약한 바람 → 얼음판 → 돌을 밂", y=300), {"type": "slideL", "at": 0.2})],
    "S09": [archive("iceRock.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 얼음 위 돌과 자국 (Norris 외, CC BY 4.0)"), {"type": "fade", "at": 0.1}),
            ("s", lower("1분에 2~5m", "200m 넘게 간 돌도 (최대 224m)", y=1150), {"type": "slideL", "at": 0.3})],
    "S10": [archive("icePanels.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 얼음판과 돌 (Norris 외, CC BY 4.0)"), {"type": "fade", "at": 0.1}),
            ("i", lower("얼음 두께 3~6mm", "바람은 초속 3~5m (산들바람)", y=1150), {"type": "slideL", "at": 0.3})],
    "S11": [archive("sunrise.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 해 뜨는 레이스트랙 (Jason Hickey, CC BY 3.0)"), {"type": "fade", "at": 0.1}),
            ("r", lower("이런 날씨는 흔치 않음", "수십 년 동안 아무도 못 봄", y=1150), {"type": "slideL", "at": 0.3})],
    "S12": [archive("trail.jpg", z=(112, 122), pan=(0, 60)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 레이스트랙 플라야 (Lgcharlot, CC BY-SA 4.0)"), {"type": "fade", "at": 0.1}),
            ("ans", pill("범인은 얼음과 바람", 540, 1080, 56, RED, WHITE), {"type": "stamp", "at": 0.8, "anchor": [540, 1080]})],
    "S13": [video("S13"), static("shade", shade()),
            ("t", head("데스밸리의 움직이는 돌", 540, 340, 84, GOLD), {"type": "pop", "at": 0.15, "anchor": [540, 300]}),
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
