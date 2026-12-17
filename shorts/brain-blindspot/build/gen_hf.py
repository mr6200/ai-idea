"""Write the HyperFrames project (../hf) for the blind-spot Short (뇌의 비밀 3화): index.html, one scene file per
beat and a captions composition. Every reveal is placed relative to a narration cue (C[i] from timeline.py), so the
film retimes itself when the voice changes.

Hands-on like episodes 1-2: the viewer closes the left eye, fixes the cross with the right eye and moves the phone
until the dot vanishes (the blind spot), then tries a broken line the brain fills in. Same ground, label, fonts and
caption style as shorts/brain-illusions.
"""
import json
import os

from timeline import C, CUES, DURATION, SCENES

ROOT = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(ROOT, "..", "hf")
W, H = 1080, 1920
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>'

YELLOW, CYAN, PINK, ORANGE, NAVY, WHITE = "#FFD23F", "#3DE0FF", "#FF5D8F", "#FF8A3D", "#11163A", "#FFFFFF"
GREY_SURROUND = "#9AA3C7"
FONTS = """
@font-face { font-family: 'Black Han Sans'; src: url('assets/fonts/BlackHanSans-Regular.ttf'); }
@font-face { font-family: 'Do Hyeon'; src: url('assets/fonts/DoHyeon-Regular.ttf'); }
@font-face { font-family: 'Jua'; src: url('assets/fonts/Jua-Regular.ttf'); }
"""
COMMON = FONTS + f"""
#root {{ position: absolute; inset: 0; overflow: hidden; }}
.fig {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
.tag {{ position: absolute; left: 50%; top: 300px; transform: translateX(-50%); padding: 10px 30px; border-radius: 40px;
       border: 3px solid {CYAN}; color: {CYAN}; font-family: 'Do Hyeon'; font-size: 40px; white-space: nowrap; }}
.q {{ position: absolute; left: 60px; right: 60px; top: 380px; text-align: center; color: {WHITE};
     font-family: 'Black Han Sans'; font-size: 78px; line-height: 1.15; }}
.stamp {{ position: absolute; left: 50%; padding: 14px 44px; border-radius: 60px; background: {PINK}; color: {WHITE};
         font-family: 'Black Han Sans'; font-size: 64px; white-space: nowrap; box-shadow: 0 8px 0 #0006; }}
.note {{ position: absolute; left: 50%; padding: 12px 34px; border-radius: 16px; background: #000a; color: {WHITE};
        border-left: 10px solid {YELLOW}; font-family: 'Do Hyeon'; font-size: 46px; white-space: nowrap; }}
"""


def tl_js(cid, steps):
    """steps: list of JS tween lines using `tl`; registered last (contract 3)."""
    return ("<script>\nconst tl = gsap.timeline({ paused: true });\n" + "\n".join(steps)
            + f'\nwindow.__timelines["{cid}"] = tl;\n</script>')


def scene_file(cid, css, body, steps):
    return (f'<template>\n<style>{COMMON}{css}</style>\n<div id="root" data-composition-id="{cid}" '
            f'data-width="{W}" data-height="{H}">\n{body}\n</div>\n{tl_js(cid, steps)}\n</template>\n')


def pop(sel, at, frm=1.5):
    return (f'tl.fromTo("{sel}", {{opacity: 0, scale: {frm}}}, '
            f'{{opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)"}}, {at:.2f});')


def fade(sel, at, dur=0.4, y=30):
    return (f'tl.fromTo("{sel}", {{opacity: 0, y: {y}}}, '
            f'{{opacity: 1, y: 0, duration: {dur}, ease: "power2.out"}}, {at:.2f});')


def stamp(id_, text, top, color=PINK):
    return (f'<div id="{id_}" class="stamp" style="top:{top}px; background:{color};">{text}</div>')


def stamp_pop(sel, at):
    # the stamp is centred with xPercent so GSAP owns its transform (contract 6)
    return (f'tl.fromTo("{sel}", {{opacity: 0, scale: 1.6, xPercent: -50}}, '
            f'{{opacity: 1, scale: 1, xPercent: -50, duration: 0.3, ease: "back.out(2.5)"}}, {at:.2f});')


def centered(id_, cls, text, top, extra=""):
    return f'<div id="{id_}" class="{cls}" style="top:{top}px; {extra}">{text}</div>'


def svg(inner):
    return f'<svg class="fig" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def loc(scene, t):
    """absolute second -> scene-local second"""
    return round(t - SCENES[scene][0], 2)


# ---------- scenes ----------
# The test cards are white so they read like a paper card on a phone. The fixation cross sits left and the target
# right, 720 px apart (about 2/3 of the screen width): on a phone held about 15-25 cm away that is the 12-15 deg
# to the temporal side where the right eye's blind spot lies (left eye closed, right eye on the cross).
CARD = "position:absolute; left:40px; top:560px; width:1000px; height:520px; border-radius:36px; background:#F7F7F2;"
FIX_X, DOT_X, CARD_Y = 180, 900, 820


def cross(id_, x, y, size=70, color="#111"):
    return (f'<g id="{id_}"><line x1="{x - size / 2}" y1="{y}" x2="{x + size / 2}" y2="{y}" stroke="{color}" stroke-width="12"/>'
            f'<line x1="{x}" y1="{y - size / 2}" x2="{x}" y2="{y + size / 2}" stroke="{color}" stroke-width="12"/></g>')


def at(i, d=0.0):
    """scene-local second of cue i (+ d)"""
    return C[i] + d


def scene_test1():
    s = "test1"
    fig = svg(cross("t1-x", FIX_X, CARD_Y) + f'<circle id="t1-dot" cx="{DOT_X}" cy="{CARD_Y}" r="46" fill="#111"/>'
              + f'<circle id="t1-ring" cx="{DOT_X}" cy="{CARD_Y}" r="80" fill="none" stroke="{PINK}" stroke-width="10" stroke-dasharray="20 12" opacity="0"/>')
    body = (f'<div id="t1-card" data-hold style="{CARD}"></div>' + fig
            + centered("t1-q", "q", "이 점, 사라지게 할 수 있을까?", 380, "font-size:68px;")
            + centered("t1-s1", "note", "① 휴대폰을 한 뼘 거리로", 1120)
            + centered("t1-s2", "note", "② 왼쪽 눈 감고 · 오른쪽 눈은 ✚만", 1120)
            + centered("t1-s3", "note", "③ 화면을 천천히 앞뒤로 ↕", 1120)
            + stamp("t1-st", "여기가 맹점!", 380))
    note = lambda sel, a, b: [  # show a step note from a to b (scene-local)
        f'tl.fromTo("{sel}", {{opacity: 0, xPercent: -50, y: 20}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.3}}, {a:.2f});',
        f'tl.to("{sel}", {{opacity: 0, duration: 0.2}}, {b:.2f});']
    steps = (note("#t1-s1", loc(s, at(1)), loc(s, at(2)) - 0.2) + note("#t1-s2", loc(s, at(2)), loc(s, at(3)) - 0.2)
             + note("#t1-s3", loc(s, at(3)), loc(s, at(5)))
             # the card breathes in and out while the viewer moves the phone (no change to the test geometry)
             + [
                f'tl.to("#t1-q", {{opacity: 0, duration: 0.2}}, {loc(s, at(5)) - 0.2:.2f});',
                f'tl.fromTo("#t1-ring", {{opacity: 0, attr: {{r: 110}}}}, {{opacity: 1, attr: {{r: 80}}, duration: 0.4}}, {loc(s, at(5)):.2f});',
                stamp_pop("#t1-st", loc(s, at(5)))])
    css = "#t1-s1, #t1-s2, #t1-s3, #t1-st { opacity: 0; }"
    return s, css, body, steps


def scene_eye():
    s = "eye"
    cx, cy, r = 540, 760, 250
    # side cut of an eye: light enters at the left through the lens, the retina lines the back (right), the optic
    # nerve leaves at the back a little below the centre; that exit is the blind spot
    nx, ny = cx + r * 0.94, cy + r * 0.34
    fig = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff10" stroke="{WHITE}" stroke-width="8"/>'
           f'<path d="M{cx + r * 0.2},{cy - r * 0.98} A{r},{r} 0 0 1 {cx + r * 0.2},{cy + r * 0.98}" fill="none" stroke="{ORANGE}" stroke-width="22"/>'
           f'<ellipse cx="{cx - r * 0.72}" cy="{cy}" rx="40" ry="110" fill="{CYAN}" fill-opacity="0.7"/>'
           f'<g id="eye-rays" stroke="{YELLOW}" stroke-width="5" stroke-dasharray="14 10">'
           f'<line x1="80" y1="{cy - 120}" x2="{cx - r * 0.72}" y2="{cy - 60}"/><line x1="80" y1="{cy + 120}" x2="{cx - r * 0.72}" y2="{cy + 60}"/>'
           f'<line x1="{cx - r * 0.72}" y1="{cy - 60}" x2="{cx + r * 0.98}" y2="{cy + 40}"/><line x1="{cx - r * 0.72}" y1="{cy + 60}" x2="{cx + r * 0.98}" y2="{cy - 40}"/></g>'
           f'<path d="M{nx - 10},{ny - 30} L{W},{ny + 10} L{W},{ny + 90} L{nx - 10},{ny + 40} Z" fill="{PINK}" fill-opacity="0.85"/>'
           f'<circle id="eye-hole" cx="{nx}" cy="{ny + 5}" r="34" fill="none" stroke="{PINK}" stroke-width="8"/>'
           f'<text x="{cx - r * 0.72}" y="{cy - 140}" font-family="Do Hyeon" font-size="40" fill="{CYAN}" text-anchor="middle">수정체</text>'
           f'<text x="{cx + 60}" y="{cy - r - 20}" font-family="Do Hyeon" font-size="40" fill="{ORANGE}" text-anchor="middle">망막 (빛 세포)</text>'
           f'<text x="{W - 150}" y="{ny + 140}" font-family="Do Hyeon" font-size="40" fill="{PINK}" text-anchor="middle">시신경</text>')
    moons = "".join(f'<circle cx="{300 + 48 * i}" cy="1150" r="21" fill="#F4E9C8"/>' for i in range(10))
    body = (svg(f'<g id="eye-fig">{fig}</g><g id="eye-moons">{moons}'
                f'<text x="540" y="1225" font-family="Do Hyeon" font-size="42" fill="{WHITE}" text-anchor="middle">맹점 너비 ≈ 보름달 10개</text></g>')
            + stamp("eye-st", "빛 세포가 없는 자리", 380))
    steps = [f'tl.fromTo("#eye-fig", {{opacity: 0, scale: 0.9, transformOrigin: "540px 760px"}}, {{opacity: 1, scale: 1, duration: 0.5}}, 0.1);',
             f'tl.fromTo("#eye-hole", {{attr: {{r: 34}}}}, {{attr: {{r: 50}}, duration: 0.5, yoyo: true, repeat: 3}}, {loc(s, at(6, 1.0)):.2f});',
             stamp_pop("#eye-st", loc(s, at(6, 1.6))),
             f'tl.fromTo("#eye-moons", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.4}}, {loc(s, at(7, 0.4)):.2f});']
    return s, "#eye-st, #eye-moons { opacity: 0; }", body, steps


def scene_why():
    s = "why"
    # two eyes' fields overlap; each has its hole where the other eye still sees
    fields = (f'<ellipse cx="420" cy="760" rx="300" ry="210" fill="{CYAN}" fill-opacity="0.22" stroke="{CYAN}" stroke-width="6"/>'
              f'<ellipse cx="660" cy="760" rx="300" ry="210" fill="{YELLOW}" fill-opacity="0.18" stroke="{YELLOW}" stroke-width="6"/>'
              f'<ellipse id="why-h1" cx="320" cy="790" rx="34" ry="46" fill="#070A1C"/>'
              f'<ellipse id="why-h2" cx="760" cy="790" rx="34" ry="46" fill="#070A1C"/>'
              f'<text x="300" y="600" font-family="Do Hyeon" font-size="40" fill="{CYAN}" text-anchor="middle">왼눈</text>'
              f'<text x="780" y="600" font-family="Do Hyeon" font-size="40" fill="{YELLOW}" text-anchor="middle">오른눈</text>')
    body = (centered("why-q", "q", "왜 몰랐을까?", 380, "font-size:84px;") + svg(f'<g id="why-f">{fields}</g>')
            + centered("why-a", "note", "두 눈이 서로 가려 줌", 1010) + centered("why-b", "note", "뇌가 주변으로 빈칸 채움", 1110))
    steps = [pop("#why-q", 0.1, 1.3),
             f'tl.fromTo("#why-f", {{opacity: 0}}, {{opacity: 1, duration: 0.4}}, {loc(s, at(9)):.2f});',
             f'tl.fromTo("#why-a", {{opacity: 0, xPercent: -50, y: 20}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.3}}, {loc(s, at(9, 0.4)):.2f});',
             f'tl.to("#why-h1, #why-h2", {{opacity: 0, duration: 0.6}}, {loc(s, at(9, 2.0)):.2f});',
             f'tl.fromTo("#why-b", {{opacity: 0, xPercent: -50, y: 20}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.3}}, {loc(s, at(9, 2.0)):.2f});']
    return s, "#why-q, #why-f, #why-a, #why-b { opacity: 0; }", body, steps


def scene_test2():
    s = "test2"
    gap0, gap1 = DOT_X - 40, DOT_X + 40
    fig = svg(cross("t2-x", FIX_X, CARD_Y)
              + f'<line x1="330" y1="{CARD_Y}" x2="{gap0}" y2="{CARD_Y}" stroke="#111" stroke-width="16"/>'
              + f'<line x1="{gap1}" y1="{CARD_Y}" x2="1010" y2="{CARD_Y}" stroke="#111" stroke-width="16"/>')
    body = (f'<div id="t2-card" data-hold style="{CARD}"></div>' + fig
            + centered("t2-q", "q", "끊어진 선 · 똑같이!", 380, "font-size:72px;")
            + centered("t2-n", "note", "왼쪽 눈 감고 ✚만 보며 앞뒤로 ↕", 1120)
            + stamp("t2-st", "이어져 보이죠?", 380))
    steps = [f'tl.fromTo("#t2-n", {{opacity: 0, xPercent: -50}}, {{opacity: 1, xPercent: -50, duration: 0.3}}, {loc(s, at(10, 1.0)):.2f});',
             f'tl.to("#t2-q", {{opacity: 0, duration: 0.2}}, {loc(s, at(11)) - 0.2:.2f});',
             stamp_pop("#t2-st", loc(s, at(11)))]
    return s, "#t2-n, #t2-st { opacity: 0; }", body, steps


def scene_hist():
    s = "hist"
    card = (f'<div id="hi-card" style="position:absolute; left:140px; top:620px; width:800px; padding:50px 40px; border-radius:30px; '
            f'background:#ffffff10; border:4px solid {CYAN}; text-align:center; opacity:0;">'
            f'<div style="font-family:\'Do Hyeon\'; font-size:52px; color:{CYAN};">1660년대 · 프랑스</div>'
            f'<div style="font-family:\'Black Han Sans\'; font-size:104px; color:{WHITE}; margin-top:18px;">에듬 마리오트</div>'
            f'<div style="font-family:\'Do Hyeon\'; font-size:46px; color:#C9CDE0; margin-top:18px;">맹점을 처음 알아낸 과학자</div></div>')
    steps = [f'tl.fromTo("#hi-card", {{opacity: 0, y: 60}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, 0.2);',
             f'tl.fromTo("#hi-card", {{scale: 1}}, {{scale: 1.04, duration: 3, ease: "sine.inOut"}}, 0.7);']
    return s, "", card, steps


def scene_octo():
    s = "octo"
    img = (f'<img id="oc-img" src="assets/img/octopus.jpg" style="position:absolute; left:40px; top:400px; width:1000px; height:500px; '
           f'object-fit:cover; border-radius:28px; border:6px solid {WHITE}; opacity:0;">')
    def retina(x, label, nerve_front, color):
        # a strip of light cells (circles) with the nerve wires either in front (towards the light) or behind
        cells = "".join(f'<circle cx="{x - 150 + 30 * i}" cy="1080" r="11" fill="{ORANGE}"/>' for i in range(11))
        wy = 1040 if nerve_front else 1120
        hole = (f'<rect x="{x - 15}" y="1060" width="30" height="40" fill="#070A1C"/>'
                f'<line x1="{x}" y1="{wy}" x2="{x}" y2="1180" stroke="{PINK}" stroke-width="10"/>') if nerve_front else ""
        return (f'<line x1="{x - 160}" y1="{wy}" x2="{x + 160}" y2="{wy}" stroke="{PINK}" stroke-width="6"/>{cells}{hole}'
                f'<text x="{x}" y="990" font-family="Black Han Sans" font-size="46" fill="{color}" text-anchor="middle">{label}</text>')
    fig = svg(f'<g id="oc-a">{retina(290, "사람 · 구멍 O", True, WHITE)}</g><g id="oc-b">{retina(790, "문어 · 구멍 X", False, YELLOW)}</g>'
              f'<text x="540" y="1240" font-family="Do Hyeon" font-size="38" fill="#C9CDE0" text-anchor="middle">분홍 = 신경, 주황 = 빛 세포 (빛은 위에서)</text>')
    body = img + fig + centered("oc-t", "tag", "AI 이미지 · 문어의 눈", 0, "top:330px; font-size:32px;")
    steps = [f'tl.fromTo("#oc-img", {{opacity: 0, scale: 1.05}}, {{opacity: 1, scale: 1, duration: 0.5}}, 0.1);',
             f'tl.fromTo("#oc-t", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 0.3);',
             f'tl.fromTo("#oc-a", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {loc(s, at(14)):.2f});',
             f'tl.fromTo("#oc-b", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {loc(s, at(14, 1.2)):.2f});']
    return s, "#oc-a, #oc-b, #oc-t { opacity: 0; }", body, steps


def scene_end():
    s = "end"
    fig = svg(cross("en-x", 300, 860, 60, WHITE) + f'<circle cx="780" cy="860" r="36" fill="{WHITE}"/>')
    body = (centered("end-t", "q", "뇌의 비밀", 560, f"font-size:140px; color:{WHITE};") + f'<g></g>' + fig
            + stamp("end-s", "구독하고 다음 비밀 보기", 1000, "#D81B5A"))
    steps = [pop("#end-t", 0.2, 1.3), stamp_pop("#end-s", 0.7)]
    return s, "#end-t, #end-s { opacity: 0; }", body, steps


BUILDERS = [scene_test1, scene_eye, scene_why, scene_test2, scene_hist, scene_octo, scene_end]


def captions():
    rows = []
    for i, (s, e, t) in enumerate(CUES):
        lines = "<br>".join(t.split("\n"))
        rows.append(f'<div id="cap{i:02d}" class="clip cap" data-start="{s}" data-duration="{round(e - s, 2)}" '
                    f'data-track-index="0"><span>{lines}</span></div>')
    css = FONTS + """
#root { position: absolute; inset: 0; }
.cap { position: absolute; left: 0; right: 0; top: 1340px; display: flex; justify-content: center; }
.cap span { display: inline-block; padding: 18px 40px; border-radius: 16px; background: rgba(0,0,0,0.34);
  font-family: 'Do Hyeon'; font-size: 54px; line-height: 1.3; color: #fff; text-align: center;
  -webkit-text-stroke: 7px rgba(0,0,0,0.7); paint-order: stroke fill; }
"""
    return ('<template>\n<style>' + css + '</style>\n<div id="root" data-composition-id="caps" '
            f'data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>\n' + "\n".join(rows)
            + '\n</div>\n' + tl_js("caps", []) + '\n</template>\n')


def index():
    hosts = []
    for sid, (s, e) in SCENES.items():
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:2"></div>')
    hosts.append(f'<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" '
                 f'data-duration="{DURATION}" data-track-index="2" data-track-kind="captions" data-width="{W}" '
                 f'data-height="{H}" style="z-index:5"></div>')
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
{GSAP}
<style>
{FONTS}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #070A1C; }}
#root {{ width: 100%; height: 100%; position: relative; }}
#bg {{ position: absolute; inset: 0; z-index: 0;
  background:
    repeating-linear-gradient(0deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 90px),
    repeating-linear-gradient(90deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 90px),
    radial-gradient(ellipse at 50% 40%, {NAVY} 0%, #070A1C 75%); }}
#label {{ position: absolute; left: 0; right: 0; top: 168px; text-align: center; z-index: 4; color: {YELLOW};
  font-family: 'Do Hyeon'; font-size: 40px; letter-spacing: 8px; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DURATION}" data-width="{W}" data-height="{H}">
<div id="bg"></div>
<div id="label" class="clip" data-start="0" data-duration="{DURATION}" data-track-index="3">뇌의 비밀</div>
{chr(10).join(hosts)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""


def main():
    os.makedirs(os.path.join(HF, "compositions"), exist_ok=True)
    ids = list(SCENES)
    for b, sid in zip(BUILDERS, ids):
        s, css, body, steps = b()
        assert s == sid, (s, sid)
        with open(os.path.join(HF, "compositions", f"{sid}.html"), "w") as f:
            f.write(scene_file(sid, css, body, steps))
    with open(os.path.join(HF, "compositions", "caps.html"), "w") as f:
        f.write(captions())
    with open(os.path.join(HF, "index.html"), "w") as f:
        f.write(index())
    print(len(ids), "scenes +", len(CUES), "captions")


if __name__ == "__main__":
    main()
