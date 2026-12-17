"""Shorts thumbnail (1080x1920 PNG): the blind-spot test card (cross + dot) with the title chosen by the user before
the thumbnail was made: 「눈 감고 따라 해 보세요, 점이 사라집니다」. HTML screenshotted with Playwright."""
import os
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")
FONTS = os.path.abspath(os.path.join(ROOT, "..", "hf", "assets", "fonts"))

FIG = ('<rect x="40" y="760" width="1000" height="520" rx="36" fill="#F7F7F2"/>'
       '<line x1="145" y1="1020" x2="215" y2="1020" stroke="#111" stroke-width="12"/>'
       '<line x1="180" y1="985" x2="180" y2="1055" stroke="#111" stroke-width="12"/>'
       '<circle cx="900" cy="1020" r="46" fill="#111"/>'
       '<circle cx="900" cy="1020" r="86" fill="none" stroke="#FF5D8F" stroke-width="10" stroke-dasharray="20 12"/>')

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
<div class="t1" style="font-size:96px; top:320px;">눈 감고 따라 해 보세요</div>
<div class="t2" style="top:470px; font-size:116px;">점이 사라집니다</div>
<svg width="1080" height="1920" viewBox="0 0 1080 1920">{FIG}</svg>
<div class="pill">왼눈 감고 ✚만 보기</div>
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
