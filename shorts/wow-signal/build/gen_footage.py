"""Documentary footage for every scene through Runpod Public Endpoints (no endpoint to create or delete).

  python gen_footage.py images   -> Seedream 4.0 stills, two seeds per scene: footage/cand/Sxx_{a,b}.jpg ($0.027 each)
  python gen_footage.py video    -> WAN 2.2 I2V 720p animates the picked still (PICK): footage/Sxx.mp4 ($0.30 per 5 s clip)
  python gen_footage.py images S07 --redo -> one more still with a new seed (Sxx_d; earlier redo seeds: none yet)
  python gen_footage.py video S03 -> redo one scene

The still decides the faces (WAN only moves it), so stills are generated first and picked by eye.
Image URLs returned by Seedream are kept in footage/urls.json and passed to WAN as its input image.
Calls go through curl because Python's urllib gets 403 from the proxy here. Needs RUNPOD_API_KEY.
"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "footage")
API = "https://api.runpod.ai/v2"
KEY = os.environ.get("RUNPOD_API_KEY", "")

LOOK = ("Documentary film still, vertical 9:16 frame, realistic photograph, 1970s American science history "
        "reconstruction, rich natural colours, 35mm film grain, cinematic. ")
NEG = ("text, letters, writing, numbers, signboard, watermark, logo, flag, modern smartphones, cartoon, "
       "illustration, 3d render, deformed face, extra fingers, distorted hands, rotated image, sideways image, "
       "satellite dish, parabolic dish antenna")

# scene -> (still prompt, motion prompt). Only VIDEO scenes are animated by WAN; real CC0 / CC BY / CC BY-SA photos
# (photos/) carry the comparison scenes (user rules). Clip jobs are submitted one at a time and their ids saved
# to footage/jobs.json (see clip()).
UP = "Upright vertical portrait photo, eye-level view, horizon level across the frame, sky at the top. "
BIG = ("a vast 1970s radio telescope with no dish antenna anywhere: an enormous flat rectangular metal mesh panel "
       "tilted back on a steel frame like a giant billboard standing at the far end, a long tall curved metal wall at "
       "the side, and between them a huge flat floor of shiny aluminium sheets in flat Ohio farmland")
SCENES = {
    "S01": (UP + "Night. " + BIG + ", under a clear starry sky with the bright Milky Way, nobody there, mysterious, "
            "wide shot from the edge of the ground plane",
            "stars twinkle and drift slowly across the night sky above the radio telescope, slow push-in"),
    "S03": (UP + "Summer afternoon, 1977. " + BIG + ", green fields and trees around it, blue sky with white clouds, "
            "wide shot at eye level", ""),
    "S05": (UP + "Long exposure night photograph: circular star trails arcing across the whole sky above " + BIG
            + ", the metal reflecting faint starlight, wide shot", ""),
    "S06": (UP + "Astrophotography of a glowing cloud of hydrogen gas in the Milky Way, soft red and pink nebula "
            "with dark dust lanes, thousands of stars, deep space, no planets", ""),
    "S07": (UP + "Close-up of two large rectangular metal horn antennas side by side on a wooden platform on the "
            "aluminium ground plane of a 1970s radio telescope, cables running from them, a giant curved metal "
            "reflector wall behind, overcast daylight", ""),
    "S09": ("Deep space astronomy visualisation, no planet, no horizon, no ground: a tiny brilliant blue-white star "
            "near the top of the frame shoots a thin straight beam of light down into a huge wispy translucent cloud "
            "of gas in the lower half, the cloud glows red and pink where the beam hits it, dense background stars",
            "a burst of bright light flashes from the tiny star and races into the dark gas cloud, which lights up "
            "with a glowing red flash, slow push-in"),
    "S12": (UP + "Night. A lone astronomer in 1970s clothes seen from behind, standing small in the middle of "
            + BIG + ", looking up at the bright Milky Way, wide shot",
            "stars wheel slowly across the sky, the astronomer stands still looking up, slow pull-back"),
}
VIDEO = ("S01", "S09", "S12")

# picked still per scene after looking at footage/cand ('a' or 'b')
PICK = {"S01": "d", "S03": "a", "S05": "d", "S06": "b", "S07": "a", "S09": "d", "S12": "e"}


def post(endpoint, payload, timeout=420):
    """runsync, then poll /status while the job is still running; retries on transient errors."""
    for attempt in range(4):
        r = subprocess.run(["curl", "-sS", "-m", "300", "-X", "POST", f"{API}/{endpoint}/runsync",
                            "-H", f"Authorization: Bearer {KEY}", "-H", "Content-Type: application/json",
                            "-d", json.dumps({"input": payload})], capture_output=True, text=True)
        try:
            res = json.loads(r.stdout)
        except json.JSONDecodeError:
            time.sleep(5 * (attempt + 1))
            continue
        t0 = time.time()
        while res.get("status") in ("IN_QUEUE", "IN_PROGRESS") and time.time() - t0 < timeout:
            time.sleep(10)
            r = subprocess.run(["curl", "-sS", f"{API}/{endpoint}/status/{res['id']}",
                                "-H", f"Authorization: Bearer {KEY}"], capture_output=True, text=True)
            res = json.loads(r.stdout)
        if res.get("status") == "COMPLETED":
            return res["output"]
        print("retry", endpoint, res.get("status"), str(res)[:200], flush=True)
        time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"{endpoint} failed")


def download(url, path):
    subprocess.run(["curl", "-sS", "-o", path, url], check=True)


def urls():
    p = os.path.join(OUT, "urls.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def still(job):
    sid, var, seed = job
    out = post("seedream-v4-t2i", {"prompt": LOOK + SCENES[sid][0], "negative_prompt": NEG,
                                    "size": "1080*1920", "seed": seed, "enable_safety_checker": True})
    download(out["result"], os.path.join(OUT, "cand", f"{sid}_{var}.jpg"))
    print(sid, var, out.get("cost"), flush=True)
    return f"{sid}_{var}", out["result"]


def run(*args):
    return json.loads(subprocess.run(["curl", "-sS", "-m", "120", *args, "-H", f"Authorization: Bearer {KEY}"],
                                     capture_output=True, text=True).stdout)


def clip(sid):
    """WAN clip for one scene. The job is submitted asynchronously and its id is written to footage/jobs.json
    before waiting, so a restarted container picks the same job up again instead of submitting (and paying for)
    a new one. A clip that is already on disk is skipped."""
    dst = os.path.join(OUT, f"{sid}.mp4")
    if os.path.exists(dst):
        print(sid, "already there", flush=True)
        return
    jp = os.path.join(OUT, "jobs.json")
    jobs = json.load(open(jp)) if os.path.exists(jp) else {}
    if sid not in jobs:
        src = urls()[f"{sid}_{PICK.get(sid, 'a')}"]
        payload = {"prompt": SCENES[sid][1] + ", realistic documentary footage, natural motion",
                   "image": src, "negative_prompt": NEG + ", morphing, flicker, jitter",
                   "size": "720*1280", "num_inference_steps": 30, "guidance": 5, "duration": 5,
                   "flow_shift": 5, "seed": 17, "enable_prompt_optimization": False, "enable_safety_checker": True}
        res = run("-X", "POST", f"{API}/wan-2-2-i2v-720/run", "-H", "Content-Type: application/json",
                  "-d", json.dumps({"input": payload}))
        jobs[sid] = res["id"]
        json.dump(jobs, open(jp, "w"), indent=1)
        print(sid, "submitted", res["id"], flush=True)
    t0 = time.time()
    while time.time() - t0 < 900:
        res = run(f"{API}/wan-2-2-i2v-720/status/{jobs[sid]}")
        if res.get("status") == "COMPLETED":
            out = res["output"]
            download(out["result"] if isinstance(out, dict) else out, dst)
            print(sid, "clip", out.get("cost") if isinstance(out, dict) else "", flush=True)
            return
        if res.get("status") not in ("IN_QUEUE", "IN_PROGRESS"):
            raise RuntimeError(f"{sid}: {str(res)[:300]}")
        time.sleep(10)
    raise RuntimeError(f"{sid}: timed out, run again to resume job {jobs[sid]}")


def main():
    os.makedirs(os.path.join(OUT, "cand"), exist_ok=True)
    stage = sys.argv[1]
    only = sys.argv[2:] or (list(SCENES) if stage == "images" else list(VIDEO))
    if stage == "images":
        seeds = (("e" if "--e" in sys.argv else "d", 4005 if "--e" in sys.argv else 4004),) if "--redo" in sys.argv else (("a", 4001), ("b", 4002))
        jobs = [(s, v, seed) for s in only if s not in ("--redo", "--e") for v, seed in seeds]
        with ThreadPoolExecutor(6) as ex:
            got = dict(ex.map(still, jobs))
        u = urls()
        u.update(got)
        json.dump(u, open(os.path.join(OUT, "urls.json"), "w"), indent=1)
    elif stage == "video":
        for sid in only:   # one at a time; each job id is saved before waiting (see clip)
            clip(sid)


if __name__ == "__main__":
    main()
