"""Full 57 s timeline: scene part animations from gen_scenes.py plus subtitle cues."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in comp seconds; "\n" splits lines
CUES = [
    (0.1, 2.8, "사람도 동물도 없는 사막에서\n돌이 혼자 움직였어요"),
    (2.9, 5.1, "미국 데스밸리의\n레이스트랙 플라야예요"),
    (5.4, 8.5, "바닥엔 돌이 지나간 자국이\n수백 미터씩 남아 있죠"),
    (8.8, 12.1, "큰 돌은 300kg이 넘는데,\n움직이는 걸 본 사람은 없었어요"),
    (12.4, 15.5, "자국은 휘어지고, 꺾이고,\n나란히 가기도 했죠"),
    (15.8, 18.2, "그래서 60년 넘게\n온갖 주장이 나왔어요"),
    (18.3, 22.1, "강한 바람, 미끄러운 진흙,\n자기장, 심지어 외계인까지요"),
    (22.4, 26.1, "2011년, 과학자들이\n돌에 GPS를 달고 카메라를 세웠어요"),
    (26.2, 29.4, "그리고 2013년 12월,\n드디어 돌이 움직이는 순간을 찍었죠"),
    (29.7, 33.6, "비밀은 얇은 얼음이었어요.\n겨울비로 생긴 얕은 물이 밤새 얼었다가"),
    (33.9, 37.7, "햇볕에 깨진 얼음판을 약한 바람이 밀자,\n얼음이 돌을 민 거예요"),
    (38.0, 41.3, "1분에 몇 미터씩,\n200미터 넘게 간 돌도 있었죠"),
    (41.6, 44.8, "얼음 두께는 겨우 몇 mm,\n바람은 산들바람 정도였어요"),
    (45.1, 48.2, "이런 날씨가 흔치 않아서\n수십 년 동안 아무도 못 본 거예요"),
    (48.5, 51.4, "범인은 외계인이 아니라\n얼음과 바람이었던 거죠"),
    (51.7, 54.3, "더 많은 미스터리가 궁금하다면\n구독해 주세요"),
]

IDLE = set()
DURATION = 57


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
