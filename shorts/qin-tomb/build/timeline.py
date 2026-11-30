"""Full 56 s timeline: scene part animations from gen_scenes.py plus subtitle cues."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in comp seconds; "\n" splits lines
CUES = [
    (0.1, 2.7, "2,200년 동안 아무도\n열지 못한 무덤이 있어요"),
    (2.8, 6.0, "중국 최초의 황제,\n진시황의 무덤이에요"),
    (6.3, 9.4, "무덤은 나무로 덮인\n거대한 흙 언덕 아래 잠들어 있죠"),
    (9.7, 12.8, "기록에 따르면 70만 명이\n수십 년 동안 지었다고 해요"),
    (13.1, 17.6, "1974년, 우물을 파던 농부들이\n땅속에서 흙으로 빚은 병사를 찾았어요"),
    (17.9, 21.4, "바로 병마용이에요.\n약 8,000명, 얼굴이 모두 달라요"),
    (21.7, 24.8, "원래는 색칠돼 있었지만,\n공기에 닿자 몇 분 만에 벗겨졌죠"),
    (25.1, 30.2, "그런데 이건 무덤을 지키는 군대일 뿐,\n진짜 무덤은 1.5km 떨어진 언덕 아래예요"),
    (30.5, 34.5, "역사가 사마천은 무덤 안에\n수은으로 강과 바다를 만들었다고\n적었어요"),
    (34.8, 37.0, "도굴꾼을 쏘는\n자동 활까지 있다고 했죠"),
    (37.3, 41.5, "전설일까요? 언덕 흙을 조사해 보니\n수은이 주변보다 훨씬 많이 나왔어요"),
    (41.8, 44.2, "그래서 중국은\n아직 무덤을 열지 않아요"),
    (44.3, 46.9, "유물이 망가질 수 있고,\n수은도 위험하거든요"),
    (47.2, 50.7, "2,200년 동안 잠든 황제,\n언젠가 그 문이 열릴까요?"),
    (51.0, 53.6, "더 많은 미스터리가 궁금하다면\n구독해 주세요"),
]

IDLE = set()
DURATION = 56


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
