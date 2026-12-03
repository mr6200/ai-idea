"""Shorts thumbnail (1080x1920 PNG): the Müller-Lyer figure big, with the title chosen by the user before the
thumbnail was made: 「어느 선이 더 길까? 99%가 틀리는 착시」. Drawn as HTML (same fonts and colours as the video)
and screenshotted with Playwright."""
import os
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")
FONTS = os.path.abspath(os.path.join(ROOT, "..", "hf", "assets", "fonts"))

L, R, TOP, BOT, FX, FY = 200, 880, 900, 1240, 80, 57
LINE = 'stroke="#FFFFFF" stroke-width="20" stroke-linecap="round" fill="none"'
FIG = (f'<path d="M{L},{TOP} L{R},{TOP} M{L + FX},{TOP - FY} L{L},{TOP} L{L + FX},{TOP + FY} '
       f'M{R - FX},{TOP - FY} L{R},{TOP} L{R - FX},{TOP + FY}" {LINE}/>'
       f'<path d="M{L},{BOT} L{R},{BOT} M{L - FX},{BOT - FY} L{L},{BOT} L{L - FX},{BOT + FY} '
       f'M{R + FX},{BOT - FY} L{R},{BOT} L{R + FX},{BOT + FY}" {LINE}/>'
       f'<text x="{(L + R) / 2}" y="{TOP - 90}" font-family="Black Han Sans" font-size="90" fill="#3DE0FF" text-anchor="middle">A</text>'
       f'<text x="{(L + R) / 2}" y="{BOT - 90}" font-family="Black Han Sans" font-size="90" fill="#FF8A3D" text-anchor="middle">B</text>')

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Black Han Sans'; src: url('file://{FONTS}/BlackHanSans-Regular.ttf'); }}
@font-face {{ font-family: 'Do Hyeon'; src: url('file://{FONTS}/DoHyeon-Regular.ttf'); }}
html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
body {{ background:
    repeating-linear-gradient(0deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 90px),
    repeating-linear-gradient(90deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 90px),
    radial-gradient(ellipse at 50% 45%, #1B2257 0%, #070A1C 75%); position: relative; }}
.label {{ position: absolute; top: 168px; width: 100%; text-align: center; color: #FFD23F; font-family: 'Do Hyeon';
  font-size: 40px; letter-spacing: 8px; }}
.t1 {{ position: absolute; top: 300px; width: 100%; text-align: center; color: #fff; font-family: 'Black Han Sans';
  font-size: 130px; line-height: 1.05; -webkit-text-stroke: 10px rgba(0,0,0,0.5); paint-order: stroke fill; }}
.t2 {{ position: absolute; top: 470px; width: 100%; text-align: center; color: #FFD23F; font-family: 'Black Han Sans';
  font-size: 104px; -webkit-text-stroke: 10px rgba(0,0,0,0.5); paint-order: stroke fill; }}
.pill {{ position: absolute; top: 1420px; left: 50%; transform: translateX(-50%); padding: 18px 50px; border-radius: 60px;
  background: #D81B5A; color: #fff; font-family: 'Black Han Sans'; font-size: 64px; white-space: nowrap; }}
svg {{ position: absolute; left: 0; top: 0; }}
</style></head><body>
<div class="label">뇌의 비밀</div>
<div class="t1">어느 선이 더 길까?</div>
<div class="t2">99%가 틀리는 착시</div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920">{FIG}</svg>
<div class="pill">A? B? 정답은 영상에서</div>
</body></html>"""

SHOT = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto(process.argv[1]);"
        "await p.waitForTimeout(500);await p.screenshot({path:process.argv[2]});await b.close();})();")


def main():
    os.makedirs(OUT, exist_ok=True)
    src = os.path.join(OUT, "thumbnail.html")
    with open(src, "w") as f:
        f.write(HTML)
    subprocess.run(["node", "-e", SHOT, "file://" + src, os.path.join(OUT, "thumbnail.png")], check=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
