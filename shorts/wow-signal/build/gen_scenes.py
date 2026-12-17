"""Overlay parts for the 12 scenes of the Wow! signal Short (1080x1920) plus the scene manifest.

Style (mystery series, episode 15): realistic documentary with real archive material (photos/: the 1977 printout,
public domain from Big Ear / NAAPO; the IAU Sagittarius chart, CC BY 3.0; a NASA/JPL magnetar artist's concept,
public domain), WAN 2.2 clips for S01 (hook), S09 (the 2024 hypothesis) and S12 (ending) and Seedream stills for
S03, S05, S06 and S07; on top sit a soft dark top/bottom shade, a small series label, Black Han Sans headlines and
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


# scene timing in seconds (cuts halfway between narration cues; a WAN clip is about 5 s)
S = {
    "S01": (0.0, 3.65), "S02": (3.65, 7.15), "S03": (7.15, 11.35), "S04": (11.35, 17.45), "S05": (17.45, 22.05),
    "S06": (22.05, 30.75), "S07": (30.75, 36.55), "S08": (36.55, 42.3), "S09": (42.3, 46.65),
    "S10": (46.65, 50.05), "S11": (50.05, 52.4), "S12": (52.4, 58.0),
}

OUTLINE = 'stroke="#000" stroke-opacity="0.8" stroke-width="8" paint-order="stroke"'


def code_bars():
    """The printout letters 6 E Q U J 5 as signal strength (0-9, then A=10 ... Z=35): a bar per letter above the
    zoomed printout, U (30) in red."""
    vals = [("6", 6), ("E", 14), ("Q", 26), ("U", 30), ("J", 19), ("5", 5)]
    out = glass(150, 352, 780, 236)
    for k, (ch, v) in enumerate(vals):
        x = 210 + k * 120
        h = v * 5.2
        col = RED if ch == "U" else GOLD
        out += (f'<rect x="{x}" y="{548 - h:.0f}" width="66" height="{h:.0f}" rx="6" fill="{col}"/>'
                + text(str(v), x + 33, 538 - h, 30, WHITE) + text(ch, x + 33, 584, 34, col, font=HEAD))
    return out


def ring(cx, cy, r, label):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="9"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 10"/>'
            + text(label, cx, cy - r - 28, 44, WHITE, font=HEAD, extra=OUTLINE))


TAG_PRINT = "실제 자료 · 1977년 출력지 (Big Ear · NAAPO, 공공 영역)"

SCENES = {
    "S01": [video("S01"), static("shade", shade()),
            ("t1", head("우주에서 딱 한 번 온", 540, 340, 92), {"type": "pop", "at": 0.15, "anchor": [540, 310]}),
            ("t2", head("Wow! 신호", 540, 500, 140, GOLD), {"type": "stamp", "at": 1.5, "anchor": [540, 450]})],
    "S02": [archive("printout.jpg", z=(100, 112), pan=(40, 0)), static("shade", shade()),
            ("tag", real_tag(TAG_PRINT), {"type": "fade", "at": 0.1}),
            ("m", lower("천문학자 제리 이먼", "빨간 펜으로 「Wow!」", y=1150), {"type": "slideL", "at": 0.5})],
    "S03": [photo("S03_a", z=(104, 112)), static("shade", shade()),
            ("b", lower("1977년 8월 15일 · 미국 오하이오 (AI 재현)", "전파망원경 「빅 이어」", y=300), {"type": "slideL", "at": 0.2})],
    "S04": [archive("printout_code.jpg", z=(100, 106)), static("shade", shade()),
            ("tag", real_tag("실제 자료 · 1977년 출력지 확대 (공공 영역)"), {"type": "fade", "at": 0.1}),
            ("bars", code_bars(), {"type": "wipeU", "at": 0.6, "dur": 1.4}),
            ("u", lower("글자 = 신호 세기 (A=10 … U=30)", "U = 잡음보다 30배 넘게 강함", y=1160, big_fill=GOLD), {"type": "slideL", "at": 2.6})],
    "S05": [photo("S05_d", z=(104, 112)), static("shade", shade()),
            ("t", head("72초", 540, 520, 200, GOLD), {"type": "stamp", "at": 2.3, "anchor": [540, 450]}),
            ("n", lower("지구가 돌며 하늘을 훑는 망원경 (AI 재현)", "한 점을 지나는 시간 = 72초", y=1150), {"type": "slideL", "at": 0.3})],
    "S06": [photo("S06_b", z=(104, 116)), static("shade", shade()),
            ("f", pill("약 1420 MHz", 540, 470, 80, GOLD), {"type": "stamp", "at": 0.5, "anchor": [540, 470]}),
            ("h", lower("수소 구름 (AI 이미지)", "우주에 가장 흔한 수소의 주파수", y=990), {"type": "slideL", "at": 1.6}),
            ("e", lower("외계 신호 찾기", "「보낸다면 이 주파수」라고 예상됨", y=1150, big_fill=GOLD), {"type": "slideL", "at": 4.85})],
    "S07": [photo("S07_a", z=(104, 112)), static("shade", shade()),
            ("h2", lower("망원경의 귀(안테나) 2개 (AI 재현)", "같은 하늘을 약 3분 간격으로 봄", y=300), {"type": "slideL", "at": 0.2}),
            ("o", pill("그런데 딱 한 번!", 540, 1180, 64, RED, WHITE), {"type": "stamp", "at": 4.2, "anchor": [540, 1180]})],
    "S08": [archive("sagittarius.png", z=(100, 106)), static("shade", shade()),
            ("tag", real_tag("실제 자료 · 궁수자리 성도 (IAU · Sky & Telescope, CC BY 3.0)"), {"type": "fade", "at": 0.1}),
            ("r", ring(465, 838, 50, "신호가 온 방향"), {"type": "pop", "at": 0.6, "anchor": [465, 838]}),
            ("n", lower("수십 년 동안 다시 찾았지만", "한 번도 다시 잡히지 않음", y=1150), {"type": "slideL", "at": 3.6})],
    "S09": [video("S09"), static("shade", shade()),
            ("h", lower("2024년 새 가설 (AI 재현)", "마그네타 폭발 → 차가운 수소 구름", y=300), {"type": "slideL", "at": 0.3})],
    "S10": [archive("magnetar.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("NASA 상상도 · 마그네타 (NASA/JPL-Caltech, 공공 영역)"), {"type": "fade", "at": 0.1}),
            ("n", lower("수소 구름이 순간 번쩍", "자연이 만든 신호였을 수도", y=1150), {"type": "slideL", "at": 0.4})],
    "S11": [archive("printout.jpg", z=(106, 112), pan=(40, 0)), static("shade", shade()),
            ("tag", real_tag(TAG_PRINT), {"type": "fade", "at": 0.1}),
            ("n", pill("단정할 증거는 아직 없음", 540, 1180, 56, RED, WHITE), {"type": "stamp", "at": 0.4, "anchor": [540, 1180]})],
    "S12": [video("S12"), static("shade", shade()),
            ("t", head("Wow! 신호", 540, 340, 120, GOLD), {"type": "pop", "at": 0.15, "anchor": [540, 300]}),
            ("sub", pill("구독하고 다음 미스터리 보기", 540, 490, 50, RED, WHITE), {"type": "pop", "at": 0.5, "anchor": [540, 490]})],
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
