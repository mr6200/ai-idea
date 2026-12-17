"""Shorts thumbnail (1080x1920 PNG): the two cafe pictures A / B of the change-blindness test with the title chosen by
the user before the thumbnail was made: 「딱 한 곳이 달라요, 찾을 수 있나요?」. HTML screenshotted with Playwright."""
import os
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "thumbnail")
FONTS = os.path.abspath(os.path.join(ROOT, "..", "hf", "assets", "fonts"))

IMG = os.path.abspath(os.path.join(ROOT, "..", "hf", "assets", "img"))


def card(pic, left, rot, tag):
    # 470 px wide card showing the cafe below the clock (window, barista, guests) so the answer is not given away; the still is 1080 wide -> scale 0.5
    return (f'<div class="card" style="left:{left}px; transform:rotate({rot}deg);">'
            f'<img src="file://{IMG}/{pic}.jpg" style="position:absolute; left:-35px; top:-345px; width:540px; height:960px;">'
            f'<div class="tag">{tag}</div></div>')


HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Black Han Sans'; src: url('file://{FONTS}/BlackHanSans-Regular.ttf'); }}
@font-face {{ font-family: 'Do Hyeon'; src: url('file://{FONTS}/DoHyeon-Regular.ttf'); }}
html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
body {{ background: linear-gradient(170deg, #1A0E3D 0%, #0C0820 55%, #061A2E 100%); position: relative; }}
.blob {{ position: absolute; border-radius: 50%; filter: blur(90px); }}
.label {{ position: absolute; left: 50%; top: 120px; transform: translateX(-50%); padding: 10px 34px; border-radius: 40px;
  background: rgba(255,255,255,0.1); border: 2px solid rgba(255,255,255,0.25); color: #FFE14D; font-family: 'Do Hyeon';
  font-size: 40px; letter-spacing: 8px; }}
.t1 {{ position: absolute; top: 250px; width: 100%; text-align: center; color: #fff; font-family: 'Black Han Sans';
  font-size: 120px; line-height: 1.05; -webkit-text-stroke: 10px rgba(0,0,0,0.45); paint-order: stroke fill; }}
.t2 {{ position: absolute; top: 400px; width: 100%; text-align: center; font-family: 'Black Han Sans'; font-size: 132px;
  background: linear-gradient(100deg, #FFE14D 0%, #FF4FA3 60%, #3DE0FF 100%); -webkit-background-clip: text;
  background-clip: text; color: transparent; }}
.card {{ position: absolute; top: 650px; width: 470px; height: 600px; border-radius: 30px; overflow: hidden;
  border: 10px solid #fff; box-shadow: 0 30px 70px #000b; background: #222; }}
.tag {{ position: absolute; left: 18px; top: 18px; padding: 4px 26px; border-radius: 40px; background: #FFE14D; color: #0C0820;
  font-family: 'Black Han Sans'; font-size: 60px; }}
.q {{ position: absolute; left: 50%; top: 865px; transform: translateX(-50%); width: 170px; height: 170px; border-radius: 50%;
  background: linear-gradient(135deg, #FF4FA3, #8B5CF6); color: #fff; font-family: 'Black Han Sans'; font-size: 120px;
  display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 10px #fff, 0 20px 50px #000a; }}
.pill {{ position: absolute; top: 1340px; left: 50%; transform: translateX(-50%); padding: 18px 50px; border-radius: 60px;
  background: linear-gradient(90deg, #FF4FA3, #8B5CF6); color: #fff; font-family: 'Black Han Sans'; font-size: 64px; white-space: nowrap; }}
</style></head><body>
<div class="blob" style="left:-200px; top:-100px; width:800px; height:800px; background:#8B5CF6; opacity:0.55;"></div>
<div class="blob" style="left:500px; top:900px; width:760px; height:760px; background:#FF4FA3; opacity:0.35;"></div>
<div class="label">뇌의 비밀</div>
<div class="t1">딱 한 곳이 달라요</div>
<div class="t2">찾을 수 있나요?</div>
{card("cafe_a", 50, -3, "A")}{card("cafe_b", 560, 3, "B")}
<div class="q">?</div>
<div class="pill">변화맹 테스트</div>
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
