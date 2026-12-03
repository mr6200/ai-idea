"""Timeline of the illusions Short (53 s): narration cues (they drive every reveal in gen_hf.py) and scene slots."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in seconds; "\n" splits caption lines. Pauses after each question give the viewer time to look.
CUES = [
    (0.3, 2.4, "이 두 선, 어느 쪽이 더 길어 보이나요?"),
    (3.3, 5.1, "대부분 아래쪽이라고 답해요"),
    (5.2, 7.7, "그런데 자를 대 보면,\n두 선은 길이가 똑같아요"),
    (7.9, 11.2, "1889년 독일의 뮐러-라이어가\n처음 발표한 착시예요"),
    (12.2, 15.2, "이번엔 가운데 주황색 원,\n아래쪽이 더 커 보이죠?"),
    (16.1, 18.6, "주변 원을 치우면,\n역시 같은 크기예요"),
    (19.4, 22.4, "이 두 회색 칸은 어때요?\n위쪽이 더 진해 보이지만"),
    (23.2, 25.3, "둘을 이어 보면\n완전히 같은 색이에요"),
    (26.4, 28.6, "철길 위 두 막대도\n사실 길이가 같아요"),
    (29.6, 32.0, "왜 이렇게 속을까요?\n눈은 사진기가 아니에요"),
    (32.1, 36.2, "뇌는 주변을 보고 크기와 거리,\n밝기를 짐작해 그림을 완성해요"),
    (36.4, 39.0, "멀리 있는 건 크게,\n그늘 속은 밝게 고쳐 보는 거죠"),
    (39.6, 42.9, "놀랍게도 새와 물고기도\n이런 착시에 속는다는 연구가 있어요"),
    (43.6, 46.6, "착시는 뇌의 고장이 아니라,\n세상을 빨리 읽는 지름길이에요"),
    (47.4, 50.2, "더 많은 뇌의 비밀이 궁금하다면\n구독해 주세요"),
]

DURATION = 53

# scene id -> (start, end); ids are the HyperFrames composition ids (gen_hf.py builds them in this order)
SCENES = {
    "ml": (0.0, 11.9), "eb": (11.9, 19.0), "ct": (19.0, 26.0), "pz": (26.0, 29.3),
    "why": (29.3, 39.3), "ani": (39.3, 43.3), "con": (43.3, 47.1), "end": (47.1, 53.0),
}


def build():
    ends = list(SCENES.values())
    for a, b in zip(ends, ends[1:]):
        assert a[1] == b[0]
    assert ends[-1][1] == DURATION
    for (s, e, _), nxt in zip(CUES, CUES[1:] + [(DURATION, 0, "")]):
        assert s < e <= nxt[0], (s, e)
    data = {"duration": DURATION, "cues": [{"start": s, "end": e, "text": t} for s, e, t in CUES]}
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return data


if __name__ == "__main__":
    d = build()
    print(len(d["cues"]), "cues,", DURATION, "s")
