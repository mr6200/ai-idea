"""Shorts thumbnail (1080x1920 PNG): the Stroop word 「초록」 in red ink, big, with the title chosen by the user before
the thumbnail was made: 「이 글자 무슨 색이에요? 10초 뇌 테스트」. Drawn as HTML (same fonts and colours as the video)
and screenshotted with Playwright."""
import os
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")
FONTS = os.path.abspath(os.path.join(ROOT, "..", "hf", "assets", "fonts"))

FIG = ('<text x="540" y="1230" font-family="Black Han Sans" font-size="380" fill="#FF4545" text-anchor="middle">초록</text>')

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
<div class="t1" style="font-size:104px; top:320px;">이 글자 무슨 색이에요?</div>
<div class="t2">10초 뇌 테스트</div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920">{FIG}</svg>
<div class="pill">글자 말고 색깔을 말하세요</div>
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
