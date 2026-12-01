"""Full 54 s timeline: scene part animations from gen_scenes.py plus subtitle cues."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in comp seconds; "\n" splits lines
CUES = [
    (0.1, 2.5, "구름 위 산꼭대기에\n버려진 돌의 도시가 있어요"),
    (2.6, 4.0, "페루의 마추픽추예요"),
    (4.3, 9.1, "해발 2,400미터가 넘는 곳,\n1450년 무렵 잉카의 왕이\n지은 별궁이었죠"),
    (9.4, 11.9, "돌은 접착제 없이\n틈 하나 없게 맞춰 쌓았어요"),
    (12.2, 15.3, "그런데 지은 지 약 100년 만에\n사람들은 이곳을 떠났어요"),
    (15.6, 19.4, "첫째, 스페인 사람들보다 먼저\n천연두가 퍼졌다는 설명이에요"),
    (19.7, 22.5, "둘째, 왕 자리를 놓고\n형제가 싸운 내전이죠"),
    (22.8, 27.5, "셋째, 스페인의 정복으로 잉카가 무너지자\n왕의 별궁도 쓸모가 없어졌다는 거예요"),
    (27.8, 29.8, "어느 하나로 단정할 증거는\n아직 없어요"),
    (30.1, 32.7, "그 뒤 마추픽추는\n숲에 덮여 잊혀졌어요"),
    (33.0, 37.4, "하지만 현지 농부들은 알고 있었죠.\n1902년 벽에 이름을 남긴 사람도 있어요"),
    (37.7, 41.8, "그리고 1911년, 미국 탐험가\n하이럼 빙엄이 세상에 알렸어요"),
    (42.1, 45.4, "그런데 반전! 원래 이름은\n마추픽추가 아니었을지도 몰라요"),
    (45.5, 48.9, "옛 기록에는 앞산 이름인\n와이나픽추로 적혀 있었거든요"),
    (49.2, 51.6, "더 많은 미스터리가 궁금하다면\n구독해 주세요"),
]

IDLE = set()
DURATION = 54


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
