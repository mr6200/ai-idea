"""Write the HyperFrames project (../hf) for the Stroop Short (뇌의 비밀 2화): index.html, one scene file per
beat and a captions composition, all timed from timeline.py (the narration cues drive every reveal).

Hands-on like episode 1: the viewer says the ink colours aloud - colour squares, matching words, then mismatched
words against a draining timer - and the film explains why the brain slows down. Same ground, label, fonts and
caption style as episode 1 (shorts/brain-illusions).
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
# ink colours (bright enough on the navy ground); words are the Korean colour names
INK = {"빨강": "#FF4545", "파랑": "#4D8BFF", "초록": "#2ED47A", "노랑": "#FFD23F", "보라": "#B46BFF"}
SQUARES = ["빨강", "파랑", "초록", "노랑", "보라", "파랑"]
MATCH = [("빨강", "빨강"), ("파랑", "파랑"), ("노랑", "노랑"), ("초록", "초록"), ("보라", "보라"), ("파랑", "파랑")]
TEST = [("빨강", "파랑"), ("초록", "노랑"), ("파랑", "빨강"), ("노랑", "보라"), ("보라", "초록"), ("빨강", "노랑")]
FINAL = [("파랑", "초록"), ("노랑", "빨강"), ("초록", "보라"), ("보라", "노랑"), ("빨강", "파랑"), ("초록", "빨강")]
# 3 rows x 2 columns, read left to right, top to bottom
GRID = [(300, 640), (780, 640), (300, 880), (780, 880), (300, 1120), (780, 1120)]


def word(id_, text, ink, x, y, size=132):
    half = 460 if size > 200 else 220
    return (f'<div id="{id_}" style="position:absolute; left:{x - half}px; top:{y - size * 0.62:.0f}px; width:{2 * half}px; white-space:nowrap; '
            f'text-align:center; font-family:\'Black Han Sans\'; font-size:{size}px; color:{INK[ink]}; opacity:0;">{text}</div>')


def grid_words(prefix, items, first, gap, steps):
    body = ""
    for i, (w, ink) in enumerate(items):
        x, y = GRID[i]
        body += word(f"{prefix}{i}", w, ink, x, y)
        steps.append(pop(f"#{prefix}{i}", first + gap * i, 1.25))
    return body


def timer(id_, s, start, dur):
    """a draining bar under the grid while the viewer answers"""
    return (f'<div id="{id_}" style="position:absolute; left:140px; top:1245px; width:800px; height:18px; border-radius:9px; '
            f'background:{YELLOW}; transform-origin:left center; opacity:0;"></div>',
            [f'tl.fromTo("#{id_}", {{opacity: 1, scaleX: 1}}, {{opacity: 1, scaleX: 0, duration: {dur}, ease: "none"}}, {start:.2f});'])


def scene_hook():
    s = "hook"
    body = (centered("hook-tag", "tag", "스트룹 테스트", 0, "top:300px")
            + centered("hook-q", "q", "글자 말고 <span style='color:#FFD23F'>색깔</span>을 말하세요", 390, "font-size:70px;")
            + word("hook-w", "초록", "빨강", 540, 860, 300))
    steps = [f'tl.fromTo("#hook-w", {{opacity: 1, scale: 1}}, {{opacity: 1, scale: 1.06, duration: 3, ease: "sine.inOut"}}, 0);']
    return s, "", body, steps


def scene_sq():
    s, steps = "sq", []
    body = centered("sq-tag", "tag", "연습 ① 색깔 네모", 0, "top:300px")
    for i, ink in enumerate(SQUARES):
        x, y = GRID[i]
        body += (f'<div id="sq{i}" style="position:absolute; left:{x - 110}px; top:{y - 90}px; width:220px; height:180px; '
                 f'border-radius:22px; background:{INK[ink]}; opacity:0;"></div>')
        steps.append(pop(f"#sq{i}", loc(s, 9.3) + 0.42 * i, 1.25))
    return s, "", body, steps


def scene_match():
    s, steps = "match", []
    body = centered("match-tag", "tag", "연습 ② 글자 = 색", 0, "top:300px") + grid_words("mt", MATCH, loc(s, 14.7), 0.42, steps)
    return s, "", body, steps


def scene_test():
    s, steps = "test", []
    body = (centered("test-tag", "tag", "실전! 색깔만 말하기", 0, f"top:300px; border-color:{PINK}; color:{PINK};")
            + grid_words("ts", TEST, loc(s, 20.6), 0.62, steps))
    t, st = timer("test-t", s, loc(s, 20.6), 4.4)
    return s, "", body + t, steps + st


def scene_slow():
    s = "slow"
    card = (f'<div id="slow-card" style="position:absolute; left:140px; top:640px; width:800px; padding:50px 40px; border-radius:30px; '
            f'background:#ffffff10; border:4px solid {CYAN}; text-align:center; opacity:0;">'
            f'<div style="font-family:\'Do Hyeon\'; font-size:52px; color:{CYAN};">1935년 · 존 리들리 스트룹</div>'
            f'<div style="font-family:\'Black Han Sans\'; font-size:112px; color:{WHITE}; margin-top:18px;">스트룹 효과</div>'
            f'<div style="font-family:\'Do Hyeon\'; font-size:46px; color:#C9CDE0; margin-top:18px;">글자와 색이 다르면 느려진다</div></div>')
    body = centered("slow-q", "q", "더 느려졌죠?", 390, "font-size:92px;") + card
    steps = [pop("#slow-q", 0.15, 1.3),
             f'tl.fromTo("#slow-card", {{opacity: 0, y: 60}}, {{opacity: 1, y: 0, duration: 0.5, ease: "power3.out"}}, {loc(s, 27.1)});',
             f'tl.fromTo("#slow-card", {{scale: 1}}, {{scale: 1.04, duration: 3.4, ease: "sine.inOut"}}, {loc(s, 27.6)});']
    return s, "#slow-q { opacity: 0; }", body, steps


def scene_why():
    s = "why"
    w = word("why-w", "빨강", "파랑", 540, 560, 170)
    lanes = (f'<div id="why-a" style="position:absolute; left:90px; top:760px; width:420px; padding:22px; border-radius:24px; '
             f'background:{YELLOW}; color:#111; text-align:center; font-family:\'Black Han Sans\'; font-size:52px; opacity:0;">'
             f'글자 읽기<div style="font-family:\'Do Hyeon\'; font-size:38px;">자동 · 빠름</div></div>'
             f'<div id="why-b" style="position:absolute; left:570px; top:760px; width:420px; padding:22px; border-radius:24px; '
             f'background:{CYAN}; color:#111; text-align:center; font-family:\'Black Han Sans\'; font-size:52px; opacity:0;">'
             f'색 말하기<div style="font-family:\'Do Hyeon\'; font-size:38px;">일부러 · 느림</div></div>')
    bang = (f'<div id="why-x" style="position:absolute; left:340px; top:950px; width:400px; text-align:center; '
            f'font-family:\'Black Han Sans\'; font-size:120px; color:{PINK}; opacity:0;">충돌!</div>')
    # side view of a head with the front part of the brain lit
    brain = svg(f'<g id="why-brain" opacity="0"><ellipse cx="540" cy="1110" rx="250" ry="150" fill="#ffffff10" stroke="{WHITE}" stroke-width="8"/>'
                f'<path d="M290,1110 A250,150 0 0 1 470,968 L470,1252 A250,150 0 0 1 290,1110 Z" fill="{PINK}" fill-opacity="0.75"/>'
                f'<text x="380" y="1125" font-family="Black Han Sans" font-size="46" fill="#fff" text-anchor="middle">앞쪽</text>'
                f'<text x="640" y="1125" font-family="Do Hyeon" font-size="44" fill="#C9CDE0" text-anchor="middle">뇌</text></g>')
    body = centered("why-q", "q", "왜 느려질까?", 330, "font-size:80px;") + w + lanes + bang + brain
    steps = [pop("#why-q", 0.1, 1.3), pop("#why-w", 0.4, 1.2),
             f'tl.fromTo("#why-a", {{opacity: 0, x: -120}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}}, {loc(s, 32.6)});',
             f'tl.fromTo("#why-b", {{opacity: 0, x: 120}}, {{opacity: 1, x: 0, duration: 0.4, ease: "power3.out"}}, {loc(s, 35.0)});',
             f'tl.to("#why-a", {{x: 40, duration: 0.25, ease: "power2.in"}}, {loc(s, 36.0)});',
             f'tl.to("#why-b", {{x: -40, duration: 0.25, ease: "power2.in"}}, {loc(s, 36.0)});',
             pop("#why-x", loc(s, 36.25), 2),
             f'tl.to("#why-x", {{opacity: 0, duration: 0.3}}, {loc(s, 38.0)});',
             f'tl.fromTo("#why-brain", {{opacity: 0}}, {{opacity: 1, duration: 0.4}}, {loc(s, 38.6)});']
    return s, "#why-q { opacity: 0; }", body, steps


def scene_use():
    s = "use"
    card = (f'<div id="use-card" style="position:absolute; left:190px; top:560px; width:700px; height:640px; border-radius:30px; '
            f'background:#F4F1E8; opacity:0;">'
            f'<div style="position:absolute; left:250px; top:-26px; width:200px; height:60px; border-radius:14px; background:#8B93B8;"></div>'
            f'<div style="position:absolute; left:0; right:0; top:80px; text-align:center; font-family:\'Black Han Sans\'; font-size:72px; color:#222;">주의력 검사</div>'
            + "".join(f'<div style="position:absolute; left:90px; top:{220 + 110 * i}px; font-family:\'Do Hyeon\'; font-size:50px; color:#333;">'
                      f'<span style="color:{c}">■</span> {t}</div>' for i, (t, c) in enumerate(
                          [("집중력", "#2ED47A"), ("방해 참기", "#FF4545"), ("빠른 판단", "#4D8BFF")]))
            + '</div>')
    body = card
    steps = [f'tl.fromTo("#use-card", {{opacity: 0, y: 80, rotation: -4}}, {{opacity: 1, y: 0, rotation: 0, duration: 0.5, ease: "back.out(1.6)"}}, 0.2);']
    return s, "", body, steps


def scene_final():
    s, steps = "final", []
    body = (centered("final-tag", "tag", "마지막 도전 · 더 빠르게!", 0, f"top:300px; border-color:{PINK}; color:{PINK};")
            + grid_words("fn", FINAL, loc(s, 47.2), 0.42, steps))
    t, st = timer("final-t", s, loc(s, 47.2), 2.9)
    return s, "", body + t, steps + st


def scene_end():
    s = "end"
    body = (centered("end-c", "q", "몇 개 맞혔나요?", 520, "font-size:96px;")
            + centered("end-d", "q", "댓글로 알려 주세요", 660, f"font-size:64px; color:{YELLOW};")
            + centered("end-t", "q", "뇌의 비밀", 860, f"font-size:140px; color:{WHITE};")
            + stamp("end-s", "구독하고 다음 비밀 보기", 1060, "#D81B5A"))
    steps = [pop("#end-c", 0.1, 1.3), pop("#end-d", 0.9, 1.2), pop("#end-t", loc(s, 53.0), 1.3), stamp_pop("#end-s", loc(s, 53.4))]
    return s, "#end-c, #end-d, #end-t, #end-s { opacity: 0; }", body, steps


BUILDERS = [scene_hook, scene_sq, scene_match, scene_test, scene_slow, scene_why, scene_use, scene_final, scene_end]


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
