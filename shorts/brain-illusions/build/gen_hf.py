"""Write the HyperFrames project (../hf) for the illusions Short: index.html, one scene file per illusion and a
captions composition, all timed from timeline.py (the narration cues drive every reveal).

Style (new series 「뇌의 비밀」, episode 1, user choice 2026-12-03): hands-on graphics. Each illusion is drawn
exactly (equal lengths, sizes and greys by construction), asked as a question, held for the viewer, then proved
with guides. Deep navy ground with a faint grid, Black Han Sans headlines, Do Hyeon captions (white, dark outline,
same place as the channel's earlier Shorts), yellow / cyan / pink / orange accents.
"""
import json
import os

from timeline import CUES, DURATION, SCENES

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

def scene_ml():
    s = "ml"
    L, R, top, bot, fx, fy = 240, 840, 760, 1040, 66, 47
    line = f'stroke="{WHITE}" stroke-width="14" stroke-linecap="round" fill="none"'
    a = (f'<path d="M{L},{top} L{R},{top} M{L + fx},{top - fy} L{L},{top} L{L + fx},{top + fy} '
         f'M{R - fx},{top - fy} L{R},{top} L{R - fx},{top + fy}" {line}/>')
    b = (f'<path d="M{L},{bot} L{R},{bot} M{L - fx},{bot - fy} L{L},{bot} L{L - fx},{bot + fy} '
         f'M{R + fx},{bot - fy} L{R},{bot} L{R + fx},{bot + fy}" {line}/>')
    g = (f'<line id="ml-g1" x1="{L}" y1="650" x2="{L}" y2="650" stroke="{CYAN}" stroke-width="6" stroke-dasharray="18 14"/>'
         f'<line id="ml-g2" x1="{R}" y1="650" x2="{R}" y2="650" stroke="{CYAN}" stroke-width="6" stroke-dasharray="18 14"/>')
    body = (centered("ml-tag", "tag", "착시 ① 길이", 0, "top:300px")
            + centered("ml-q", "q", "어느 선이 더 길까?", 380)
            + svg(f'<g id="ml-a">{a}</g><g id="ml-b">{b}</g>{g}')
            + stamp("ml-s", "똑같은 길이!", 1105)
            + centered("ml-n", "note", "1889년 · 뮐러-라이어 착시", 1215))
    steps = [
             f'tl.fromTo("#ml-g1", {{attr: {{y2: 650}}}}, {{attr: {{y2: 1150}}, duration: 0.6, ease: "power2.inOut"}}, {loc(s, 5.9)});',
             f'tl.fromTo("#ml-g2", {{attr: {{y2: 650}}}}, {{attr: {{y2: 1150}}, duration: 0.6, ease: "power2.inOut"}}, {loc(s, 6.05)});',
             stamp_pop("#ml-s", loc(s, 7.1)),
             f'tl.fromTo("#ml-n", {{opacity: 0, xPercent: -50, y: 30}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.4}}, {loc(s, 8.0)});']
    css = "#ml-s, #ml-n { opacity: 0; }"
    return s, css, body, steps


def scene_eb():
    s = "eb"
    import math
    c1, c2, r = (540, 650), (540, 1080), 56
    parts = []
    for i in range(6):
        a = math.pi * 2 * i / 6 + math.pi / 6
        parts.append(f'<circle cx="{c1[0] + 175 * math.cos(a):.1f}" cy="{c1[1] + 175 * math.sin(a):.1f}" r="78" fill="{GREY_SURROUND}"/>')
    big = "".join(parts)
    parts = []
    for i in range(8):
        a = math.pi * 2 * i / 8
        parts.append(f'<circle cx="{c2[0] + 92 * math.cos(a):.1f}" cy="{c2[1] + 92 * math.sin(a):.1f}" r="24" fill="{GREY_SURROUND}"/>')
    small = "".join(parts)
    centers = (f'<circle cx="{c1[0]}" cy="{c1[1]}" r="{r}" fill="{ORANGE}"/>'
               f'<circle cx="{c2[0]}" cy="{c2[1]}" r="{r}" fill="{ORANGE}"/>')
    rings = (f'<circle id="eb-r1" cx="{c1[0]}" cy="{c1[1]}" r="{r + 12}" fill="none" stroke="{CYAN}" stroke-width="5" stroke-dasharray="12 10"/>'
             f'<circle id="eb-r2" cx="{c2[0]}" cy="{c2[1]}" r="{r + 12}" fill="none" stroke="{CYAN}" stroke-width="5" stroke-dasharray="12 10"/>')
    body = (centered("eb-tag", "tag", "착시 ② 크기", 0, "top:300px")
            + svg(f'<g id="eb-big">{big}</g><g id="eb-small">{small}</g>{centers}<g id="eb-rings">{rings}</g>')
            + stamp("eb-s", "같은 크기!", 380))
    steps = [f'tl.fromTo("#eb-big, #eb-small", {{opacity: 1}}, {{opacity: 0, duration: 0.6, ease: "power1.inOut"}}, {loc(s, 16.9)});',
             f'tl.fromTo("#eb-rings", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {loc(s, 17.5)});',
             f'tl.to("#eb-tag", {{opacity: 0, duration: 0.15}}, {loc(s, 17.9) - 0.15});', stamp_pop("#eb-s", loc(s, 17.9))]
    return s, "#eb-s, #eb-rings { opacity: 0; }", body, steps


def scene_ct():
    s = "ct"
    grey = "#7F7F7F"
    fig = (f'<rect x="190" y="440" width="700" height="360" rx="24" fill="#F3F3F3"/>'
           f'<rect x="190" y="860" width="700" height="360" rx="24" fill="#161616"/>'
           f'<rect x="450" y="530" width="180" height="180" fill="{grey}"/>'
           f'<rect x="450" y="950" width="180" height="180" fill="{grey}"/>'
           f'<rect id="ct-bar" x="495" y="710" width="90" height="0" fill="{grey}"/>')
    body = (centered("ct-tag", "tag", "착시 ③ 밝기", 0, "top:300px") + svg(fig) + stamp("ct-s", "같은 색!", 360))
    steps = [f'tl.fromTo("#ct-bar", {{attr: {{height: 0}}}}, {{attr: {{height: 240}}, duration: 0.7, ease: "power2.inOut"}}, {loc(s, 23.6)});',
             f'tl.to("#ct-tag", {{opacity: 0, duration: 0.15}}, {loc(s, 24.6) - 0.15});', stamp_pop("#ct-s", loc(s, 24.6))]
    return s, "#ct-s { opacity: 0; }", body, steps


def scene_pz():
    s = "pz"
    rails = (f'<line x1="300" y1="1250" x2="500" y2="470" stroke="#C9CDE0" stroke-width="10"/>'
             f'<line x1="780" y1="1250" x2="580" y2="470" stroke="#C9CDE0" stroke-width="10"/>')
    sleepers = ""
    for t in (0.04, 0.14, 0.26, 0.38, 0.5, 0.61, 0.71, 0.8, 0.88):
        y = 1250 - 780 * t
        xl, xr = 300 + 200 * t - 40 * (1 - t), 780 - 200 * t + 40 * (1 - t)
        sleepers += f'<line x1="{xl:.0f}" y1="{y:.0f}" x2="{xr:.0f}" y2="{y:.0f}" stroke="#6E7491" stroke-width="{4 + 8 * (1 - t):.0f}"/>'
    bars = (f'<rect x="420" y="628" width="240" height="24" rx="6" fill="{YELLOW}"/>'
            f'<rect x="420" y="1098" width="240" height="24" rx="6" fill="{YELLOW}"/>')
    g = (f'<line id="pz-g1" x1="420" y1="580" x2="420" y2="580" stroke="{CYAN}" stroke-width="6" stroke-dasharray="18 14"/>'
         f'<line id="pz-g2" x1="660" y1="580" x2="660" y2="580" stroke="{CYAN}" stroke-width="6" stroke-dasharray="18 14"/>')
    body = centered("pz-tag", "tag", "착시 ④ 원근", 0, "top:300px") + svg(sleepers + rails + bars + g) + stamp("pz-s", "같은 길이!", 380)
    steps = [f'tl.fromTo("#pz-g1", {{attr: {{y2: 580}}}}, {{attr: {{y2: 1170}}, duration: 0.6, ease: "power2.inOut"}}, {loc(s, 27.2)});',
             f'tl.fromTo("#pz-g2", {{attr: {{y2: 580}}}}, {{attr: {{y2: 1170}}, duration: 0.6, ease: "power2.inOut"}}, {loc(s, 27.35)});',
             f'tl.to("#pz-tag", {{opacity: 0, duration: 0.15}}, {loc(s, 28.0) - 0.15});', stamp_pop("#pz-s", loc(s, 28.0))]
    return s, "#pz-s { opacity: 0; }", body, steps


def chip(id_, text, x, y, color):
    return (f'<div id="{id_}" style="position:absolute; left:{x}px; top:{y}px; padding:12px 34px; border-radius:40px; '
            f'background:{color}; color:#111; font-family:\'Black Han Sans\'; font-size:58px; opacity:0;">{text}</div>')


def scene_why():
    s = "why"
    cam = (f'<g id="why-cam" transform="translate(540 700)">'
           f'<rect x="-190" y="-110" width="380" height="250" rx="34" fill="none" stroke="{WHITE}" stroke-width="14"/>'
           f'<rect x="-80" y="-150" width="160" height="50" rx="12" fill="{WHITE}"/>'
           f'<circle cx="0" cy="15" r="78" fill="none" stroke="{WHITE}" stroke-width="14"/>'
           f'<circle cx="0" cy="15" r="30" fill="{WHITE}"/></g>'
           f'<g id="why-x"><line x1="320" y1="520" x2="760" y2="900" stroke="{PINK}" stroke-width="22" stroke-linecap="round"/>'
           f'<line x1="760" y1="520" x2="320" y2="900" stroke="{PINK}" stroke-width="22" stroke-linecap="round"/></g>')
    brain = (f'<g id="why-brain"><circle cx="540" cy="760" r="170" fill="{PINK}" fill-opacity="0.18" stroke="{PINK}" stroke-width="10"/>'
             f'<text x="540" y="815" font-family="Black Han Sans" font-size="150" fill="{WHITE}" text-anchor="middle">뇌</text></g>')
    body = (centered("why-q", "q", "왜 속을까?", 380)
            + svg(cam + brain)
            + chip("why-c1", "크기", 140, 520, YELLOW) + chip("why-c2", "거리", 700, 560, CYAN) + chip("why-c3", "밝기", 430, 990, ORANGE)
            + stamp("why-s", "짐작해서 완성!", 1150)
            + centered("why-e1", "note", "멀리 있는 것 → 크게", 1000)
            + centered("why-e2", "note", "그늘 속 → 밝게", 1110))
    steps = [f'tl.fromTo("#why-q", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.4}}, 0.1);',
             f'tl.fromTo("#why-cam", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {loc(s, 30.4)});',
             f'tl.fromTo("#why-x", {{opacity: 0, scale: 1.4, transformOrigin: "540px 710px"}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}}, {loc(s, 31.0)});',
             f'tl.to("#why-cam, #why-x", {{opacity: 0, duration: 0.3}}, {loc(s, 32.0)});',
             f'tl.fromTo("#why-brain", {{opacity: 0, scale: 0.6, transformOrigin: "540px 760px"}}, {{opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)"}}, {loc(s, 32.2)});',
             pop("#why-c1", loc(s, 33.4)), pop("#why-c2", loc(s, 33.95)), pop("#why-c3", loc(s, 34.7)),
             stamp_pop("#why-s", loc(s, 35.4)),
             f'tl.to("#why-c3, #why-s", {{opacity: 0, duration: 0.3}}, {loc(s, 36.2)});',
             f'tl.fromTo("#why-e1", {{opacity: 0, xPercent: -50, y: 30}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.35}}, {loc(s, 36.5)});',
             f'tl.fromTo("#why-e2", {{opacity: 0, xPercent: -50, y: 30}}, {{opacity: 1, xPercent: -50, y: 0, duration: 0.35}}, {loc(s, 37.7)});']
    css = ("#why-cam, #why-x, #why-brain, #why-s, #why-e1, #why-e2 { opacity: 0; } "
           "#why-q { opacity: 0; }")
    return s, css, body, steps


def scene_ani():
    s = "ani"
    img = ('position:absolute; left:40px; width:1000px; height:400px; object-fit:cover; border-radius:28px; '
           f'border:6px solid {WHITE};')
    body = (f'<img id="ani-p" src="assets/img/pigeon.jpg" style="{img} top:420px;">'
            f'<img id="ani-f" src="assets/img/fish.jpg" style="{img} top:850px;">'
            + centered("ani-q", "q", "동물도 속는다!", 290, "font-size:84px;")
            + centered("ani-t", "tag", "AI 이미지 · 실험 동물 예: 비둘기 · 구피", 0, "top:1262px; font-size:32px;"))
    steps = [f'tl.fromTo("#ani-p", {{opacity: 0, x: -80}}, {{opacity: 1, x: 0, duration: 0.45, ease: "power3.out"}}, 0.1);',
             f'tl.fromTo("#ani-f", {{opacity: 0, x: 80}}, {{opacity: 1, x: 0, duration: 0.45, ease: "power3.out"}}, 0.45);',
             pop("#ani-q", 0.8, 1.3),
             f'tl.fromTo("#ani-t", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, 1.0);']
    return s, "#ani-p, #ani-f, #ani-q, #ani-t { opacity: 0; } #ani-t { transform: translateX(-50%); }", body, steps


def scene_end1():
    s = "con"
    body = (centered("con-a", "q", "착시 = 뇌의 고장?", 560, f"color:{WHITE};")
            + svg(f'<line id="con-x" x1="200" y1="680" x2="880" y2="560" stroke="{PINK}" stroke-width="20" stroke-linecap="round"/>')
            + centered("con-b", "q", "세상을 빨리 읽는<br>뇌의 지름길", 820, f"color:{YELLOW}; font-size:96px;"))
    steps = [f'tl.fromTo("#con-a", {{opacity: 0, y: 30}}, {{opacity: 1, y: 0, duration: 0.4}}, 0.2);',
             f'tl.fromTo("#con-x", {{opacity: 0}}, {{opacity: 1, duration: 0.25}}, 1.4);',
             pop("#con-b", 1.9, 1.3)]
    return s, "#con-a, #con-x, #con-b { opacity: 0; }", body, steps


def scene_end2():
    s = "end"
    L, R, y, fx, fy = 300, 780, 860, 50, 36
    ml = (f'<path d="M{L},{y} L{R},{y} M{L - fx},{y - fy} L{L},{y} L{L - fx},{y + fy} M{R + fx},{y - fy} L{R},{y} L{R + fx},{y + fy}" '
          f'stroke="{YELLOW}" stroke-width="12" stroke-linecap="round" fill="none"/>')
    body = (centered("end-t", "q", "뇌의 비밀", 560, f"font-size:140px; color:{WHITE};")
            + svg(f'<g id="end-ml">{ml}</g>')
            + stamp("end-s", "구독하고 다음 비밀 보기", 1000, "#D81B5A"))
    steps = [pop("#end-t", 0.2, 1.3),
             f'tl.fromTo("#end-ml", {{opacity: 0}}, {{opacity: 1, duration: 0.4}}, 0.6);',
             stamp_pop("#end-s", 0.7)]
    return s, "#end-t, #end-ml, #end-s { opacity: 0; }", body, steps


BUILDERS = [scene_ml, scene_eb, scene_ct, scene_pz, scene_why, scene_ani, scene_end1, scene_end2]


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
