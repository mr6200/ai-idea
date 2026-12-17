"""Write the HyperFrames project (../hf) for the change-blindness Short (뇌의 비밀 3화): index.html, one scene file
per beat and a captions composition. Every reveal is placed relative to a narration cue (C[i] from timeline.py), so
the film retimes itself when the voice changes.

Hands-on like episodes 1-2, with a richer look than the discarded blind-spot cut (user: 「화면 디자인」 was the
problem): moving colour glow + film grain behind everything, illustrated scenes (Seedream) in tilted photo cards, the
flicker test (picture A / grey blank / picture B, as in Rensink, O'Regan & Clark 1997) with a countdown ring, a zoom
reveal, a bar chart, a door that really slides across the frame (Simons & Levin 1998) and a spotlight for attention.
"""
import os

from timeline import C, CUES, DURATION, SCENES

ROOT = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(ROOT, "..", "hf")
W, H = 1080, 1920
GSAP = '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>'

YELLOW, CYAN, PINK, VIOLET, WHITE = "#FFE14D", "#3DE0FF", "#FF4FA3", "#8B5CF6", "#FFFFFF"
INK = "#0C0820"
FONTS = """
@font-face { font-family: 'Black Han Sans'; src: url('assets/fonts/BlackHanSans-Regular.ttf'); }
@font-face { font-family: 'Do Hyeon'; src: url('assets/fonts/DoHyeon-Regular.ttf'); }
@font-face { font-family: 'Jua'; src: url('assets/fonts/Jua-Regular.ttf'); }
"""
COMMON = FONTS + f"""
#root {{ position: absolute; inset: 0; overflow: hidden; }}
.wrap {{ position: absolute; inset: 0; }}
.fig {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
.card {{ position: absolute; left: 70px; top: 250px; width: 940px; height: 1040px; border-radius: 34px; overflow: hidden;
        border: 10px solid {WHITE}; box-shadow: 0 30px 70px #000a, 0 0 0 3px #ffffff30; background: #222; }}
.card .zoom {{ position: absolute; inset: 0; }}
.card img {{ position: absolute; left: 0; width: 940px; height: 1671px; }}
.blank {{ position: absolute; inset: 0; background: #808080; }}
.chip {{ position: absolute; padding: 10px 28px; border-radius: 40px; font-family: 'Black Han Sans'; font-size: 44px;
        color: {INK}; background: {YELLOW}; box-shadow: 0 6px 0 #0007; white-space: nowrap; }}
.stamp {{ position: absolute; left: 50%; padding: 16px 48px; border-radius: 60px; color: {WHITE};
         background: linear-gradient(90deg, {PINK}, {VIOLET}); font-family: 'Black Han Sans'; font-size: 66px;
         white-space: nowrap; box-shadow: 0 10px 0 #0008, 0 0 40px {PINK}88; }}
.glass {{ position: absolute; border-radius: 30px; background: rgba(255,255,255,0.08); border: 2px solid rgba(255,255,255,0.2);
         box-shadow: 0 20px 50px #0006; }}
.grad {{ background: linear-gradient(100deg, {YELLOW} 0%, {PINK} 55%, {CYAN} 100%); -webkit-background-clip: text;
        background-clip: text; color: transparent; }}
.label {{ font-family: 'Do Hyeon'; color: {WHITE}; }}
"""

# picture placement inside a card: the 1080x1920 still is shown 940 px wide (scale 0.8704); TOP = source row at
# the card's top edge. SPOT = the changed thing in source pixels -> card pixels for the reveal ring and zoom.
SC = 940 / 1080
PICS = {"cafe": {"top": 200, "spot": (474, 522), "r": 190}, "street": {"top": 560, "spot": (500, 980), "r": 260}}


def card_xy(pic, x, y):
    return round(x * SC), round((y - PICS[pic]["top"]) * SC)


def tl_js(cid, steps):
    return ("<script>\nconst tl = gsap.timeline({ paused: true });\n" + "\n".join(steps)
            + f'\nwindow.__timelines["{cid}"] = tl;\n</script>')


def scene_file(cid, css, body, steps):
    return (f'<template>\n<style>{COMMON}{css}</style>\n<div id="root" data-composition-id="{cid}" '
            f'data-width="{W}" data-height="{H}">\n<div class="wrap" id="{cid}-w">{body}</div>\n</div>\n'
            f'{tl_js(cid, [enter(cid)] + steps)}\n</template>\n')


def enter(cid):
    """every scene pushes in from slightly below with a small zoom (the cut itself gets a flash in index.html)"""
    return (f'tl.fromTo("#{cid}-w", {{opacity: 0, y: 50, scale: 0.96}}, '
            f'{{opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "power3.out"}}, 0);')


def pop(sel, at, frm=1.5, x=False):
    xp = ", xPercent: -50" if x else ""
    return (f'tl.fromTo("{sel}", {{opacity: 0, scale: {frm}{xp}}}, '
            f'{{opacity: 1, scale: 1{xp}, duration: 0.35, ease: "back.out(2)"}}, {at:.2f});')


def fade(sel, at, dur=0.4, y=30):
    return (f'tl.fromTo("{sel}", {{opacity: 0, y: {y}}}, '
            f'{{opacity: 1, y: 0, duration: {dur}, ease: "power2.out"}}, {at:.2f});')


def out(sel, at, dur=0.25):
    return f'tl.to("{sel}", {{opacity: 0, duration: {dur}}}, {at:.2f});'


def svg(inner, id_=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<svg{i} class="fig" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


def loc(scene, t):
    return round(t - SCENES[scene][0], 2)


def at(i, d=0.0):
    return C[i] + d


# ---------- the flicker test ----------
def flicker_card(p, pic):
    top = -round(PICS[pic]["top"] * SC)
    sx, sy = card_xy(pic, *PICS[pic]["spot"])
    r = round(PICS[pic]["r"] * SC)
    rings = "".join(f'<circle class="{p}-ping" cx="{sx}" cy="{sy}" r="{r}" fill="none" stroke="{YELLOW}" stroke-width="10"/>'
                    for _ in range(2))
    return (f'<div id="{p}-card" class="card"><div id="{p}-zoom" class="zoom">'
            f'<img id="{p}-a" src="assets/img/{pic}_a.jpg" style="top:{top}px;">'
            f'<img id="{p}-b" src="assets/img/{pic}_b.jpg" style="top:{top}px; opacity:0;">'
            f'<div id="{p}-blank" class="blank" style="opacity:0;"></div>'
            f'<svg style="position:absolute; left:0; top:0; width:940px; height:1671px;" viewBox="0 0 940 1671">{rings}</svg>'
            f'</div></div>'
            # A / B badge (top-left) and countdown ring (top-right), overlapping the card edge
            f'<div id="{p}-ab" class="chip" style="left:40px; top:212px; font-size:50px; padding:8px 30px;">'
            f'<span id="{p}-abt">A</span></div>'
            f'<div id="{p}-clock" style="position:absolute; left:880px; top:186px; width:160px; height:160px;">'
            f'<svg viewBox="0 0 160 160" style="position:absolute; inset:0;"><circle cx="80" cy="80" r="70" fill="{INK}" stroke="#ffffff30" stroke-width="12"/>'
            f'<circle id="{p}-arc" cx="80" cy="80" r="70" fill="none" stroke="{YELLOW}" stroke-width="12" stroke-linecap="round" '
            f'stroke-dasharray="440" stroke-dashoffset="0" transform="rotate(-90 80 80)"/></svg>'
            f'<div id="{p}-num" style="position:absolute; inset:0; display:flex; align-items:center; justify-content:center; '
            f'font-family:\'Black Han Sans\'; font-size:66px; color:{WHITE};">6</div></div>')


def flicker_steps(p, t0, t1):
    """A 0.8 s, grey blank 0.15 s, B 0.8 s, blank 0.15 s ... from t0 to t1 (scene-local); ends on A."""
    st, t, show_b = [], t0, False
    while t + 0.8 < t1 - 0.1:
        t += 0.8
        st.append(f'tl.set("#{p}-blank", {{opacity: 1}}, {t:.2f});')
        t += 0.15
        show_b = not show_b
        st.append(f'tl.set("#{p}-blank", {{opacity: 0}}, {t:.2f});')
        st.append(f'tl.set("#{p}-b", {{opacity: {1 if show_b else 0}}}, {t:.2f});')
        st.append(f'tl.set("#{p}-abt", {{textContent: "{"B" if show_b else "A"}"}}, {t:.2f});')
    st.append(f'tl.set("#{p}-b", {{opacity: 0}}, {t1:.2f});')
    st.append(f'tl.set("#{p}-abt", {{textContent: "A"}}, {t1:.2f});')
    # countdown: arc empties, the number counts down whole seconds
    st.append(f'tl.fromTo("#{p}-arc", {{strokeDashoffset: 0}}, {{strokeDashoffset: 440, duration: {t1 - t0:.2f}, ease: "none"}}, {t0:.2f});')
    n = int(t1 - t0)
    for k in range(n + 1):
        st.append(f'tl.set("#{p}-num", {{textContent: "{max(n - k, 0)}"}}, {t0 + k + (t1 - t0 - n):.2f});')
    st.append(out(f"#{p}-clock", t1 + 0.1))
    return st


def reveal_steps(p, pic, t):
    """stop on A, ring the change, zoom in on it, then toggle A/B with no blank so the change jumps out"""
    sx, sy = card_xy(pic, *PICS[pic]["spot"])
    oy = sy  # zoom origin in card pixels
    st = [f'tl.fromTo(".{p}-ping", {{opacity: 0, scale: 1.8, transformOrigin: "{sx}px {sy}px"}}, '
          f'{{opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)", stagger: 0.12}}, {t:.2f});',
          f'tl.fromTo("#{p}-zoom", {{scale: 1}}, {{scale: 1.45, transformOrigin: "{sx}px {oy}px", duration: 0.7, ease: "power2.inOut"}}, {t + 0.3:.2f});']
    for k, tt in enumerate((t + 1.0, t + 1.6, t + 2.2, t + 2.8)):
        b = k % 2 == 0
        st.append(f'tl.set("#{p}-b", {{opacity: {1 if b else 0}}}, {tt:.2f});')
        st.append(f'tl.set("#{p}-abt", {{textContent: "{"B" if b else "A"}"}}, {tt:.2f});')
    return st


def scene_test1():
    s = "test1"
    body = flicker_card("t1", "cafe") + f'<div id="t1-st" class="stamp" style="top:1150px;">시계가 통째로 사라짐!</div>'
    t0, t1 = 0.35, loc(s, at(1))
    steps = flicker_steps("t1", t0, t1) + reveal_steps("t1", "cafe", t1) + [
        f'tl.fromTo("#t1-card", {{rotation: -1.5}}, {{rotation: 1.2, duration: {t1:.2f}, ease: "sine.inOut"}}, 0);',
        pop("#t1-st", loc(s, at(1, 1.0)), 1.6, x=True)]
    return s, "#t1-st { opacity: 0; }", body, steps


def scene_test2():
    s = "test2"
    body = (flicker_card("t2", "street") + f'<div id="t2-st" class="stamp" style="top:1150px;">빨강이 파랑으로!</div>'
            + f'<div id="t2-go" class="chip" style="left:50%; top:600px; font-size:96px; padding:20px 60px; background:{PINK}; color:{WHITE};">한 번 더!</div>')
    t0, t1 = loc(s, at(7, 1.7)), loc(s, at(8))
    steps = flicker_steps("t2", t0, t1) + reveal_steps("t2", "street", t1) + [
        pop("#t2-go", 0.15, 1.8, x=True), out("#t2-go", t0 - 0.25, 0.2),
        f'tl.fromTo("#t2-card", {{rotation: 1.5}}, {{rotation: -1.2, duration: {t1:.2f}, ease: "sine.inOut"}}, 0);',
        pop("#t2-st", loc(s, at(8, 1.0)), 1.6, x=True)]
    return s, "#t2-st, #t2-go { opacity: 0; }", body, steps


# ---------- explanation ----------
def eye_icon(id_, cx, cy, w, color=WHITE, sw=14):
    h = w * 0.55
    return (f'<g id="{id_}"><path class="{id_}-s" d="M{cx - w / 2},{cy} Q{cx},{cy - h} {cx + w / 2},{cy} Q{cx},{cy + h} {cx - w / 2},{cy} Z" '
            f'fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<circle class="{id_}-s" cx="{cx}" cy="{cy}" r="{w * 0.17}" fill="none" stroke="{color}" stroke-width="{sw}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{w * 0.07}" fill="{color}"/></g>')


def scene_name():
    s = "name"
    word = "".join(f'<span class="nm-ch grad" style="display:inline-block;">{c}</span>' for c in "변화맹")
    body = (svg(eye_icon("nm-eye", 540, 560, 420, CYAN) +
                f'<line id="nm-slash" x1="330" y1="740" x2="750" y2="380" stroke="{PINK}" stroke-width="22" stroke-linecap="round"/>')
            + f'<div style="position:absolute; left:0; right:0; top:820px; text-align:center; font-family:\'Black Han Sans\'; font-size:230px; line-height:1;">{word}</div>'
            + f'<div id="nm-en" class="label" style="position:absolute; left:0; right:0; top:1090px; text-align:center; font-size:48px; letter-spacing:14px; color:#C9C3F0;">CHANGE BLINDNESS</div>')
    steps = [f'tl.fromTo(".nm-eye-s", {{strokeDasharray: 1400, strokeDashoffset: 1400}}, {{strokeDashoffset: 0, duration: 0.8, ease: "power2.out"}}, 0.1);',
             f'tl.fromTo(".nm-ch", {{opacity: 0, y: -120, rotation: -12}}, {{opacity: 1, y: 0, rotation: 0, duration: 0.45, ease: "back.out(2.2)", stagger: 0.12}}, {loc(s, at(2, 0.9)):.2f});',
             f'tl.fromTo("#nm-slash", {{strokeDasharray: 560, strokeDashoffset: 560}}, {{strokeDashoffset: 0, duration: 0.35, ease: "power3.in"}}, {loc(s, at(2, 1.5)):.2f});',
             fade("#nm-en", loc(s, at(2, 1.7)))]
    return s, "#nm-en { opacity: 0; }", body, steps


def mini(id_, pic, x, y, w, h, img_scale=0.7778, cx=474, cy=522, extra=""):
    """small card cropped around (cx, cy) of a still"""
    iw, ih = round(1080 * img_scale), round(1920 * img_scale)
    left, top = round(w / 2 - cx * img_scale), round(h / 2 - cy * img_scale)
    return (f'<div id="{id_}" style="position:absolute; left:{x}px; top:{y}px; width:{w}px; height:{h}px; border-radius:22px; '
            f'overflow:hidden; border:7px solid {WHITE}; box-shadow:0 16px 40px #0009; background:#222; {extra}">'
            f'<img src="assets/img/{pic}.jpg" style="position:absolute; left:{left}px; top:{top}px; width:{iw}px; height:{ih}px;"></div>')


def scene_exp():
    s = "exp"
    y = 470
    row = (mini("ex-a", "cafe_a", 60, y, 280, 330, 0.5)
           + f'<div id="ex-g" style="position:absolute; left:400px; top:{y}px; width:280px; height:330px; border-radius:22px; background:#808080; '
             f'border:7px solid {WHITE}; box-shadow:0 16px 40px #0009; display:flex; align-items:center; justify-content:center; '
             f'font-family:\'Black Han Sans\'; font-size:64px; color:{WHITE};">0.08초</div>'
           + mini("ex-b", "cafe_b", 740, y, 280, 330, 0.5)
           + f'<div id="ex-lab" class="label" style="position:absolute; left:0; right:0; top:{y + 350}px; text-align:center; font-size:44px; color:#C9C3F0;">'
             f'그림 A&nbsp;&nbsp;&gt;&nbsp;&nbsp;빈 화면&nbsp;&nbsp;&gt;&nbsp;&nbsp;그림 B&nbsp;&nbsp;&gt;&nbsp;&nbsp;반복</div>')
    bars = (f'<div id="ex-chart" class="glass" style="left:60px; top:900px; width:960px; height:380px;">'
            f'<div class="label" style="position:absolute; left:40px; top:34px; font-size:44px;">찾는 데 걸린 시간</div>'
            f'<div class="label" style="position:absolute; left:40px; top:120px; font-size:40px; color:{CYAN};">빈 화면 없을 때</div>'
            f'<div id="ex-b1" style="position:absolute; left:40px; top:175px; width:80px; height:56px; border-radius:12px; background:{CYAN};"></div>'
            f'<div id="ex-v1" style="position:absolute; left:140px; top:172px; font-family:\'Black Han Sans\'; font-size:52px; color:{CYAN};">약 1초</div>'
            f'<div class="label" style="position:absolute; left:40px; top:250px; font-size:40px; color:{PINK};">빈 화면이 끼면</div>'
            f'<div id="ex-b2" style="position:absolute; left:40px; top:305px; width:620px; height:56px; border-radius:12px; '
            f'background:linear-gradient(90deg, {PINK}, {VIOLET});"></div>'
            f'<div id="ex-v2" style="position:absolute; left:680px; top:302px; font-family:\'Black Han Sans\'; font-size:52px; color:{PINK};">10초+</div></div>')
    body = (f'<div id="ex-chip" class="chip" style="left:50%; top:330px;">1997년 실험</div>' + row + bars)
    hop = [f'tl.fromTo("#ex-a, #ex-g, #ex-b", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.35, stagger: 0.35, ease: "back.out(1.6)"}}, {loc(s, at(3, 0.8)):.2f});',
           fade("#ex-lab", loc(s, at(3, 2.0)))]
    # the blank card pulses like the flicker
    hop += [f'tl.fromTo("#ex-g", {{scale: 1}}, {{scale: 1.08, duration: 0.15, yoyo: true, repeat: 5}}, {loc(s, at(3, 2.4)):.2f});']
    steps = [pop("#ex-chip", 0.2, 1.4, x=True)] + hop + [
        f'tl.fromTo("#ex-chart", {{opacity: 0, y: 40}}, {{opacity: 1, y: 0, duration: 0.35}}, {loc(s, at(4)):.2f});',
        f'tl.fromTo("#ex-b1", {{width: 0}}, {{width: 80, duration: 0.4, ease: "power2.out"}}, {loc(s, at(4, 0.3)):.2f});',
        fade("#ex-v1", loc(s, at(4, 0.5)), 0.3, 10),
        f'tl.fromTo("#ex-b2", {{width: 0}}, {{width: 620, duration: 1.2, ease: "power2.out"}}, {loc(s, at(4, 1.1)):.2f});',
        pop("#ex-v2", loc(s, at(4, 2.2)), 1.6)]
    return s, "#ex-v1, #ex-v2, #ex-lab { opacity: 0; } #ex-chip { opacity: 0; }", body, steps


def scene_why():
    s = "why"
    # two rows: without a blank the change flashes at one place (a ping on the clock grabs the eye); with a blank the
    # whole picture changes at once and pings everywhere drown the real one
    w, h = 430, 400

    def row(p, y, title, sub, col):
        img_a = mini(f"{p}-ma", "cafe_a", 70, y, w, h)
        img_b = mini(f"{p}-mb", "cafe_b", 70, y, w, h, extra="opacity:0;")
        blank = (f'<div id="{p}-gb" style="position:absolute; left:70px; top:{y}px; width:{w}px; height:{h}px; border-radius:22px; '
                 f'background:#808080; border:7px solid {WHITE}; opacity:0;"></div>')
        txt = (f'<div id="{p}-t" style="position:absolute; left:540px; top:{y + 90}px; width:480px;">'
               f'<div style="font-family:\'Black Han Sans\'; font-size:58px; color:{col}; line-height:1.1;">{title}</div>'
               f'<div class="label" style="font-size:44px; margin-top:14px;">{sub}</div></div>')
        return img_a + img_b + blank + txt

    cx, cy = 70 + w / 2, 330 + h / 2   # clock is in the middle of the mini card
    one = "".join(f'<circle class="wy-p1" cx="{cx}" cy="{cy}" r="90" fill="none" stroke="{YELLOW}" stroke-width="9"/>' for _ in range(3))
    import random
    rnd = random.Random(7)
    many = "".join(f'<circle class="wy-p2" cx="{70 + rnd.randint(40, w - 40)}" cy="{820 + rnd.randint(40, h - 40)}" r="{rnd.randint(30, 60)}" '
                   f'fill="none" stroke="{YELLOW}" stroke-width="7"/>' for _ in range(16))
    body = (row("w1", 330, "깜빡! 여기다", "바뀐 곳이 눈길을 끎", YELLOW) + row("w2", 820, "어디지?", "신호가 묻혀 버림", PINK)
            + svg(one + many))
    s1, s2 = loc(s, at(5, 0.3)), loc(s, at(6, 0.2))
    steps = [fade("#w1-ma", 0.1), fade("#w1-t", loc(s, at(5, 0.6))),
             f'tl.fromTo("#w1-t", {{scale: 1}}, {{scale: 1, duration: 0.01}}, 0);']
    t = s1
    for k in range(4):   # A <-> B with no blank: ping on the clock at every switch
        steps.append(f'tl.set("#w1-mb", {{opacity: {1 if k % 2 == 0 else 0}}}, {t:.2f});')
        steps.append(f'tl.set(".wy-p1", {{opacity: 1, scale: 0.4, svgOrigin: "{cx} {cy}"}}, {t:.2f});')
        steps.append(f'tl.to(".wy-p1", {{opacity: 0, scale: 1.4, duration: 0.6, stagger: 0.1, ease: "power2.out"}}, {t:.2f});')
        t += 0.8
    steps += [fade("#w2-ma", s2 - 0.3), fade("#w2-t", loc(s, at(6, 0.8)))]
    t = s2
    for k in range(3):   # A, blank, B, blank: pings all over the card
        steps.append(f'tl.set("#w2-gb", {{opacity: 1}}, {t:.2f});')
        steps.append(f'tl.set("#w2-gb", {{opacity: 0}}, {t + 0.15:.2f});')
        steps.append(f'tl.set("#w2-mb", {{opacity: {1 if k % 2 == 0 else 0}}}, {t + 0.15:.2f});')
        steps.append(f'tl.set(".wy-p2", {{opacity: 1, scale: 0.3, transformOrigin: "50% 50%"}}, {t + 0.1:.2f});')
        steps.append(f'tl.to(".wy-p2", {{opacity: 0, scale: 1.3, duration: 0.7, stagger: 0.02, ease: "power2.out"}}, {t + 0.1:.2f});')
        t += 0.9
    css = "#w1-t, #w2-t, #w2-ma { opacity: 0; } .wy-p1, .wy-p2 { opacity: 0; }"
    return s, css, body, steps


# ---------- the door study ----------
def scene_door():
    s = "door"
    card = (f'<div id="dr-card" class="card"><img id="dr-1" src="assets/img/door1.jpg" style="top:-180px;">'
            f'<img id="dr-3" src="assets/img/door3.jpg" style="top:-180px; opacity:0;"></div>')
    door = (f'<img id="dr-door" src="assets/img/door.jpg" style="position:absolute; left:0; top:200px; width:540px; height:1133px; '
            f'border-radius:8px; box-shadow: 30px 0 60px #000c;">')
    chip = f'<div id="dr-chip" class="chip" style="left:50%; top:200px;">1998년 | 미국 대학 캠퍼스</div>'
    # before / after faces and the 15-person tally
    pair = (mini("dr-f1", "door1", 90, 300, 420, 460, 1.0, 270, 620)
            + mini("dr-f3", "door3", 570, 300, 420, 460, 1.0, 300, 840)
            + f'<div id="dr-arrow" style="position:absolute; left:490px; top:470px; width:100px; text-align:center; font-family:\'Black Han Sans\'; font-size:64px; color:{YELLOW};">VS</div>'
            + f'<div id="dr-diff" class="label" style="position:absolute; left:0; right:0; top:790px; text-align:center; font-size:46px;">'
              f'<span style="color:{YELLOW};">키</span>,&nbsp;<span style="color:{YELLOW};">옷</span>,&nbsp;<span style="color:{YELLOW};">목소리</span>&nbsp;모두 다름</div>')
    people = ""
    for k in range(15):
        x, y = 160 + (k % 5) * 190, 880 + (k // 5) * 112
        people += (f'<g class="dr-pp" id="dr-p{k}"><circle cx="{x}" cy="{y}" r="24" fill="#ffffff55"/>'
                   f'<path d="M{x - 40},{y + 85} Q{x - 40},{y + 32} {x},{y + 32} Q{x + 40},{y + 32} {x + 40},{y + 85} Z" fill="#ffffff55"/></g>')
    tally = svg(people, "dr-ppl") + (
        f'<div id="dr-leg" style="position:absolute; left:0; right:0; top:1222px; text-align:center; font-family:\'Black Han Sans\'; font-size:48px;">'
        f'<span style="color:{PINK};">● 몰랐음 8</span>&nbsp;&nbsp;&nbsp;<span style="color:{CYAN};">● 알아챔 7</span></div>')
    body = card + door + chip + pair + tally
    sw = loc(s, at(10, 1.0))           # door starts crossing as 「문짝이 지나가는」 is said
    cross = 1.8
    steps = [pop("#dr-chip", loc(s, at(9, 1.5)), 1.4, x=True),
             f'tl.fromTo("#dr-card", {{rotation: -1}}, {{rotation: 1, duration: 6, ease: "sine.inOut"}}, 0);',
             f'tl.fromTo("#dr-door", {{x: -620}}, {{x: 1180, duration: {cross}, ease: "none"}}, {sw:.2f});',
             f'tl.set("#dr-3", {{opacity: 1}}, {sw + cross * 0.62:.2f});',
             out("#dr-chip", sw - 0.2, 0.2),
             # tally: the card leaves, the two faces come in, then 8 of 15 people turn pink
             f'tl.to("#dr-card", {{opacity: 0, scale: 0.9, duration: 0.3}}, {loc(s, at(11)) - 0.1:.2f});',
             f'tl.fromTo("#dr-f1, #dr-f3", {{opacity: 0, y: 60}}, {{opacity: 1, y: 0, duration: 0.4, stagger: 0.15, ease: "back.out(1.6)"}}, {loc(s, at(11, 0.1)):.2f});',
             pop("#dr-arrow", loc(s, at(11, 0.5))),
             fade("#dr-diff", loc(s, at(11, 0.8))),
             f'tl.fromTo(".dr-pp", {{opacity: 0, scale: 0.5, transformOrigin: "50% 50%"}}, {{opacity: 1, scale: 1, duration: 0.25, stagger: 0.04}}, {loc(s, at(11, 1.6)):.2f});']
    pinks = [0, 2, 3, 5, 7, 9, 11, 13]
    for n, k in enumerate(pinks):
        steps.append(f'tl.to("#dr-p{k} circle, #dr-p{k} path", {{fill: "{PINK}", duration: 0.15}}, {loc(s, at(11, 2.4)) + n * 0.12:.2f});')
    for k in sorted(set(range(15)) - set(pinks)):
        steps.append(f'tl.to("#dr-p{k} circle, #dr-p{k} path", {{fill: "{CYAN}", duration: 0.15}}, {loc(s, at(11, 3.0)):.2f});')
    steps.append(fade("#dr-leg", loc(s, at(11, 2.6))))
    css = "#dr-chip, #dr-f1, #dr-f3, #dr-arrow, #dr-diff, #dr-leg { opacity: 0; } .dr-pp { opacity: 0; }"
    return s, css, body, steps


def scene_brain():
    s = "brain"
    # attention as a spotlight: only the lit circle is really seen, the rest of the cafe stays a dim guess
    top = -round(200 * SC)
    card = (f'<div id="br-card" class="card"><img src="assets/img/cafe_a.jpg" style="top:{top}px; filter:blur(5px) saturate(0.6);">'
            f'<div id="br-lit" style="position:absolute; left:0; top:0; width:300px; height:300px; border-radius:50%; overflow:hidden; '
            f'box-shadow:0 0 0 2000px rgba(8,4,24,0.72), 0 0 0 8px {YELLOW}, 0 0 50px 10px {YELLOW}88;">'
            f'<img id="br-sharp" src="assets/img/cafe_a.jpg" style="position:absolute; width:940px; height:1671px; left:0; top:{top}px;"></div></div>')
    tags = (f'<div id="br-chip" class="chip" style="left:50%; top:200px; background:{YELLOW};">주의 = 스포트라이트</div>')
    body = card + tags
    # path of the spotlight in card pixels (circle centre): barista -> cat -> clock
    path = [(560, 870), (170, 990), (412, 280)]
    steps = []
    t = 0.1
    for k, (x, y) in enumerate(path):
        sel = {"x": x - 150, "y": y - 150}
        if k == 0:
            steps.append(f'tl.set("#br-lit", {{x: {sel["x"]}, y: {sel["y"]}}}, 0);')
            steps.append(f'tl.set("#br-sharp", {{x: {-sel["x"]}, y: {-sel["y"]}}}, 0);')
        else:
            steps.append(f'tl.to("#br-lit", {{x: {sel["x"]}, y: {sel["y"]}, duration: 0.8, ease: "power2.inOut"}}, {t:.2f});')
            steps.append(f'tl.to("#br-sharp", {{x: {-sel["x"]}, y: {-sel["y"]}, duration: 0.8, ease: "power2.inOut"}}, {t:.2f});')
        t += 1.2
    steps.append(pop("#br-chip", loc(s, at(12, 1.6)), 1.5, x=True))
    return s, "#br-chip { opacity: 0; }", body, steps


def scene_end():
    s = "end"
    body = (svg(eye_icon("en-eye", 540, 560, 360, CYAN, 12))
            + f'<div id="en-t" class="grad" style="position:absolute; left:0; right:0; top:760px; text-align:center; font-family:\'Black Han Sans\'; font-size:150px;">뇌의 비밀</div>'
            + f'<div id="en-s" class="stamp" style="top:1010px; background:linear-gradient(90deg, #E8174B, {PINK});">구독하고 다음 비밀 보기</div>')
    steps = [f'tl.fromTo(".en-eye-s", {{strokeDasharray: 1200, strokeDashoffset: 1200}}, {{strokeDashoffset: 0, duration: 0.7}}, 0.1);',
             pop("#en-t", 0.3, 1.3), pop("#en-s", 0.8, 1.6, x=True),
             f'tl.to("#en-s", {{scale: 0.92, duration: 0.12, yoyo: true, repeat: 1}}, 1.6);']
    return s, "#en-t, #en-s { opacity: 0; }", body, steps


BUILDERS = [scene_test1, scene_name, scene_exp, scene_why, scene_test2, scene_door, scene_brain, scene_end]


def captions():
    rows = []
    for i, (s, e, t) in enumerate(CUES):
        lines = "<br>".join(t.split("\n"))
        rows.append(f'<div id="cap{i:02d}" class="clip cap" data-start="{s}" data-duration="{round(e - s, 2)}" '
                    f'data-track-index="0"><span>{lines}</span></div>')
    css = FONTS + """
#root { position: absolute; inset: 0; }
.cap { position: absolute; left: 0; right: 0; top: 1340px; display: flex; justify-content: center; }
.cap span { display: inline-block; padding: 18px 40px; border-radius: 22px; background: rgba(12,8,32,0.55);
  border: 2px solid rgba(255,255,255,0.18);
  font-family: 'Do Hyeon'; font-size: 54px; line-height: 1.3; color: #fff; text-align: center;
  -webkit-text-stroke: 7px rgba(0,0,0,0.7); paint-order: stroke fill; }
"""
    return ('<template>\n<style>' + css + '</style>\n<div id="root" data-composition-id="caps" '
            f'data-width="{W}" data-height="{H}" data-layout-allow-caption-zone>\n' + "\n".join(rows)
            + '\n</div>\n' + tl_js("caps", []) + '\n</template>\n')


GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.55 0'/></filter>"
         "<rect width='300' height='300' filter='url(%23n)'/></svg>")


def index():
    hosts = []
    for sid, (s, e) in SCENES.items():
        hosts.append(f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="{W}" data-height="{H}" style="z-index:2"></div>')
    hosts.append(f'<div id="caps" data-composition-id="caps" data-composition-src="compositions/caps.html" data-start="0" '
                 f'data-duration="{DURATION}" data-track-index="2" data-track-kind="captions" data-width="{W}" '
                 f'data-height="{H}" style="z-index:5"></div>')
    cuts = [st for st, _ in list(SCENES.values())[1:]]
    flashes = 'tl.set("#flash", {opacity: 0}, 0);\n' + "\n".join(f'tl.set("#flash", {{opacity: 0.55}}, {t:.2f});\ntl.to("#flash", {{opacity: 0, duration: 0.3, ease: "power2.out"}}, {t:.2f});' for t in cuts)
    d = DURATION
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
{GSAP}
<style>
{FONTS}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {INK}; }}
#root {{ width: 100%; height: 100%; position: relative; }}
#bg {{ position: absolute; inset: 0; z-index: 0; background: linear-gradient(170deg, #1A0E3D 0%, #0C0820 55%, #061A2E 100%); }}
.blob {{ position: absolute; border-radius: 50%; filter: blur(90px); opacity: 0.55; z-index: 0; }}
#b1 {{ left: -200px; top: -100px; width: 800px; height: 800px; background: {VIOLET}; }}
#b2 {{ left: 500px; top: 700px; width: 760px; height: 760px; background: {PINK}; opacity: 0.35; }}
#b3 {{ left: -150px; top: 1250px; width: 700px; height: 700px; background: #0EA5B7; opacity: 0.45; }}
#grain {{ position: absolute; inset: 0; z-index: 6; opacity: 0.07; background-image: url("{GRAIN}"); pointer-events: none; }}
#flash {{ position: absolute; inset: 0; z-index: 7; background: #fff; opacity: 0; pointer-events: none; }}
#label {{ position: absolute; left: 50%; top: 120px; z-index: 4; padding: 10px 34px; border-radius: 40px;
  background: rgba(255,255,255,0.1); border: 2px solid rgba(255,255,255,0.25); color: {YELLOW};
  font-family: 'Do Hyeon'; font-size: 40px; letter-spacing: 8px; white-space: nowrap; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}">
<div id="bg"></div>
<div id="b1" class="blob"></div><div id="b2" class="blob"></div><div id="b3" class="blob"></div>
<div id="label" class="clip" data-start="0" data-duration="{d}" data-track-index="3">뇌의 비밀</div>
{chr(10).join(hosts)}
<div id="grain"></div>
<div id="flash"></div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.set("#label", {{ xPercent: -50 }}, 0);
tl.fromTo("#b1", {{ x: 0, y: 0 }}, {{ x: 380, y: 520, duration: {d / 2:.1f}, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0);
tl.fromTo("#b2", {{ x: 0, y: 0 }}, {{ x: -520, y: -380, duration: {d / 2:.1f}, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0);
tl.fromTo("#b3", {{ x: 0, y: 0, scale: 1 }}, {{ x: 420, y: -260, scale: 1.3, duration: {d / 2:.1f}, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0);
{flashes}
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
