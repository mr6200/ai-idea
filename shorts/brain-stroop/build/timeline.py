"""Timeline of the Stroop Short (58 s): narration cues (they drive every reveal in gen_hf.py) and scene slots."""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (start, end, text) in seconds; "\n" splits caption lines. Pauses after each question give the viewer time to look.
CUES = [
    (0.3, 3.1, "글자 말고, 이 글자의 색깔을 말해 보세요"),
    (3.9, 6.2, "생각보다 헷갈리죠? 연습부터 해 볼게요"),
    (6.5, 9.3, "먼저 색깔 네모예요.\n소리 내서 빨리 말해 보세요"),
    (12.4, 14.6, "쉽죠? 이번엔 글자와 색이 같아요"),
    (17.7, 20.5, "이제 진짜예요.\n글자 말고 색깔만 말하세요!"),
    (25.3, 26.8, "아까보다 훨씬 느려졌죠?"),
    (26.9, 31.1, "1935년 미국 심리학자\n스트룹이 발표해서\n스트룹 효과라고 불러요"),
    (31.4, 34.6, "글을 익힌 뇌는\n글자를 보면 저절로 읽어 버려요"),
    (34.8, 38.0, "색을 말하려는 뇌와\n글자를 읽은 뇌가\n서로 부딪치는 거죠"),
    (38.1, 41.5, "그 충돌을 정리하느라\n뇌의 앞쪽이 바빠지고,\n시간이 더 걸려요"),
    (41.7, 44.6, "그래서 이 테스트는\n집중력을 재는 검사에도 쓰여요"),
    (44.9, 47.1, "마지막 도전!\n이번엔 더 빨리 넘어가요"),
    (50.3, 52.9, "몇 개나 맞혔나요?\n댓글로 알려 주세요"),
    (53.0, 55.7, "더 많은 뇌의 비밀이 궁금하다면\n구독해 주세요"),
]

DURATION = 58

# scene id -> (start, end); ids are the HyperFrames composition ids (gen_hf.py builds them in this order)
SCENES = {
    "hook": (0.0, 6.4), "sq": (6.4, 12.3), "match": (12.3, 17.6), "test": (17.6, 25.2), "slow": (25.2, 31.3),
    "why": (31.3, 41.6), "use": (41.6, 44.8), "final": (44.8, 50.2), "end": (50.2, 58.0),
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
