"""Full timeline: scene part animations from gen_scenes.py plus subtitle cues."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in comp seconds; "\n" splits lines
CUES = [
    (0.1, 3.5, '1977년 여름, 우주에서\n딱 한 번 온 신호가 있어요'),
    (3.8, 7.0, '한 천문학자가 출력지를 보다가\n「Wow!」라고 적은 신호죠'),
    (7.3, 11.2, '미국 오하이오의 전파망원경\n「빅 이어」가 외계 신호를 찾다 잡았어요'),
    (11.5, 17.3, '6EQUJ5는 신호의 세기예요.\nU는 잡음보다 30배 넘게 강하다는 뜻이죠'),
    (17.6, 21.9, '지구가 돌며 망원경이 하늘을 훑는\n72초 동안 솟았다 사라졌어요'),
    (22.2, 26.5, '주파수는 약 1420메가헤르츠,\n우주에 가장 흔한 수소의 주파수예요'),
    (26.8, 30.6, '외계인이 신호를 보낸다면\n쓸 거라고 예상한 바로 그 주파수였죠'),
    (30.9, 34.2, '더 이상한 건, 망원경 귀가 두 개라\n3분 뒤 한 번 더 잡혀야 했는데'),
    (34.9, 36.4, '신호는 단 한 번뿐이었어요'),
    (36.7, 39.7, '방향은 궁수자리.\n수십 년 동안 다시 찾았지만'),
    (40.4, 42.0, '그 신호는 다시 오지 않았어요'),
    (42.6, 46.5, '2024년엔 새 가설이 나왔어요.\n마그네타라는 별의 폭발이'),
    (46.8, 49.7, '차가운 수소 구름을\n순간 번쩍이게 했다는 거예요'),
    (50.4, 52.1, '하지만 아직 단정할 증거는 없어요'),
    (52.7, 55.2, '더 많은 미스터리가 궁금하다면\n구독해 주세요'),
]

IDLE = set()
DURATION = 58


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
