"""Overlay parts for the 13 scenes of the Qin Shi Huang tomb Short (1080x1920) plus the scene manifest.

Style (mystery series, episode 13): realistic documentary built on real photos of the Qin Shi Huang mausoleum and
the Terracotta Army (photos/, CC BY / CC BY-SA, marked 「실제 사진」 with author and licence), WAN 2.2 clips for S01
(hook), S08 (mercury rivers) and S13 (ending) and Seedream stills for S03, S06 and S09; on top sit a soft dark
top/bottom shade, a small series label, Black Han Sans headlines and lower-third cards (dark glass box + gold
bar, Do Hyeon). Subtitles are white Do Hyeon with a dark outline (gen_subtitles.py).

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
    "S01": (0.0, 6.15), "S02": (6.15, 9.55), "S03": (9.55, 12.95), "S04": (12.95, 17.75), "S05": (17.75, 21.55),
    "S06": (21.55, 24.95), "S07": (24.95, 30.35), "S08": (30.35, 34.65), "S09": (34.65, 37.15),
    "S10": (37.15, 41.65), "S11": (41.65, 47.05), "S12": (47.05, 50.85), "S13": (50.85, 56.0),
}

OUTLINE = 'stroke="#000" stroke-opacity="0.8" stroke-width="8" paint-order="stroke"'

SCENES = {
    "S01": [video("S01"), static("shade", shade()),
            ("t1", head("2,200년 동안 닫힌 무덤", 540, 340, 88), {"type": "pop", "at": 0.15, "anchor": [540, 310]}),
            ("t2", head("진시황릉", 540, 490, 130, GOLD), {"type": "stamp", "at": 2.8, "anchor": [540, 450]})],
    "S02": [archive("mound.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 진시황릉 봉분 (wit, CC BY-SA 2.0)"), {"type": "fade", "at": 0.1}),
            ("m", lower("중국 시안 · 진시황릉", "나무로 덮인 거대한 흙 언덕", y=1150), {"type": "slideL", "at": 0.3})],
    "S03": [photo("S03_a", z=(104, 112)), static("shade", shade()),
            ("w", lower("사마천의 기록 (AI 재현)", "70만 명 · 수십 년 동안 공사", y=300), {"type": "slideL", "at": 0.2})],
    "S04": [archive("pit1.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 병마용 1호갱 (Maros Mraz, CC BY-SA 3.0)"), {"type": "fade", "at": 0.1}),
            ("f", lower("1974년 · 우물 파던 농부들", "흙으로 빚은 병사 발견", y=1150), {"type": "slideL", "at": 0.3})],
    "S05": [archive("faces.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 병마용 (Peter Dowley, CC BY 2.0)"), {"type": "fade", "at": 0.1}),
            ("n", lower("병마용", "약 8,000명 · 얼굴이 모두 다름", y=1150), {"type": "slideL", "at": 0.3})],
    "S06": [photo("S06_a", z=(104, 112)), static("shade", shade()),
            ("p", lower("원래는 채색 (AI 재현)", "공기에 닿자 몇 분 만에 벗겨짐", y=300), {"type": "slideL", "at": 0.2})],
    "S07": [archive("map.jpg", z=(100, 106)), static("shade", shade()),
            ("tag", real_tag("실제 자료 · 진시황릉 배치도 (Bairuilong, CC BY-SA 3.0)"), {"type": "fade", "at": 0.1}),
            ("d", lower("병마용 = 무덤을 지키는 군대", "진짜 무덤은 약 1.5km 떨어진 언덕 아래", y=1150), {"type": "slideL", "at": 0.5})],
    "S08": [video("S08"), static("shade", shade()),
            ("h", lower("사마천 「사기」의 기록 (AI 재현)", "수은으로 만든 강과 바다", y=300), {"type": "slideL", "at": 0.2})],
    "S09": [photo("S09_a", z=(104, 112)), static("shade", shade()),
            ("c", lower("같은 기록 (AI 재현)", "도굴꾼을 쏘는 자동 활", y=300), {"type": "slideL", "at": 0.2})],
    "S10": [archive("mound_north.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 진시황릉 북쪽 (Legolas1024, CC BY-SA 4.0)"), {"type": "fade", "at": 0.1}),
            ("q", head("전설일까?", 540, 470, 96, GOLD), {"type": "pop", "at": 0.2, "anchor": [540, 440]}),
            ("hg", lower("언덕 흙 조사 결과", "수은이 주변보다 훨씬 많이 나옴", y=1150), {"type": "slideL", "at": 1.6})],
    "S11": [archive("pit_v.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 병마용 1호갱 (Joe Hart, CC BY 2.0)"), {"type": "fade", "at": 0.1}),
            ("no", lower("무덤은 아직 열지 않음", "유물 훼손 우려 · 수은 위험", y=1150), {"type": "slideL", "at": 0.3})],
    "S12": [archive("closeup.jpg", z=(100, 108)), static("shade", shade()),
            ("tag", real_tag("실제 사진 · 병마용 (J. Arpon, CC BY-SA 3.0)"), {"type": "fade", "at": 0.1}),
            ("e", pill("언젠가 열릴까?", 540, 1180, 56, RED, WHITE), {"type": "stamp", "at": 1.6, "anchor": [540, 1180]})],
    "S13": [video("S13"), static("shade", shade()),
            ("t", head("진시황릉", 540, 340, 110, GOLD), {"type": "pop", "at": 0.15, "anchor": [540, 300]}),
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
