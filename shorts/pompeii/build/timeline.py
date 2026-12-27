"""Full timeline: scene part animations from gen_scenes.py plus subtitle cues."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

from gen_narration import SR, read_wav, spoken, synthesize
from lines import LINES

GAP, TAIL = 0.32, 2.9   # pause between lines; room after the last line for the subscribe taps


def _cues():
    t, out = 0.1, []
    for line in LINES:
        n = len(read_wav(synthesize(spoken(line)))) / SR
        out.append((round(t, 2), round(t + n, 2), line))
        t += n + GAP
    return out


# (start, end, text) in comp seconds, from the real length of each TTS clip
CUES = _cues()
DURATION = round((CUES[-1][1] + TAIL) * 10) / 10
IDLE = set()

# how many narration lines each scene S01..S13 carries; cuts fall in the pause before the next scene's first line
SPLIT = [1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 2]


def scenes_times():
    assert sum(SPLIT) == len(CUES)
    cuts, i = [0.0], 0
    for n in SPLIT[:-1]:
        i += n
        cuts.append(round(CUES[i][0] - GAP / 2, 2))
    cuts.append(DURATION)
    return {f"S{k + 1:02d}": (cuts[k], cuts[k + 1]) for k in range(len(SPLIT))}


def build():
    with open(os.path.join(ROOT, "manifest_scenes.json")) as f:
        scenes = json.load(f)
    for sc in scenes:
        for p in sc["parts"]:
            if (sc["id"], p["name"]) in IDLE:
                p["idle"] = "bob"
    for a, b in zip(scenes, scenes[1:]):
        assert a["end"] == b["start"], (a["id"], b["id"])
    assert scenes[-1]["end"] == DURATION
    for (s, e, _), nxt in zip(CUES, CUES[1:] + [(DURATION, 0, "")]):
        assert s < e <= nxt[0], (s, e)
    data = {"duration": DURATION, "fps": 30, "width": 1080, "height": 1920,
            "scenes": scenes, "cues": [{"start": s, "end": e, "text": t} for s, e, t in CUES]}
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return data


if __name__ == "__main__":
    d = build()
    print(len(d["scenes"]), "scenes,", len(d["cues"]), "cues")
