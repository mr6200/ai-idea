"""Timeline of the change-blindness Short (뇌의 비밀 3화): narration lines -> cue times -> scene slots.

Cue times come from the real TTS clip lengths in tts/ (gen_narration.py caches them); a line not synthesized yet
gets an estimate, so the HyperFrames scenes can be built before the voice exists and retimed with no other change.
Every reveal in gen_hf.py is placed relative to a cue (C[i]), never at a hard-coded second.
"""
import hashlib
import json
import os
import wave

ROOT = os.path.dirname(os.path.abspath(__file__))

LINES = [
    "딱 한 곳이 달라요.\n찾아보세요!",
    "정답은 여기!\n커다란 시계가 통째로 사라졌어요",
    "이렇게 큰 변화도 놓치는 걸\n변화맹이라고 해요",
    "1997년 실험에선 그림 사이에\n0.08초 빈 화면만 넣었는데",
    "1초면 찾던 변화를\n10초 넘게 못 찾기도 했어요",
    "원래는 바뀐 곳이 깜빡여서\n눈길을 끌거든요",
    "그런데 빈 화면이 끼면\n그 신호가 묻혀 버려요",
    "이번엔 거리예요.\n다시 찾아보세요!",
    "정답! 커다란 버스 색이\n통째로 바뀌었어요",
    "사람이 바뀌어도 그럴까요?\n1998년 미국의 실험이에요",
    "길을 묻던 사람이,\n문짝이 지나가는 순간 바뀌었어요",
    "키도, 옷도, 목소리도 달랐는데\n15명 중 8명이 몰랐대요",
    "뇌는 모든 걸 저장하지 않고,\n주의를 준 것만 기억하거든요",
    "더 많은 뇌의 비밀이 궁금하다면\n구독해 주세요",
]
# extra silence before a line (seconds): time for the viewer to search the flicker, and breaths at scene changes
PAUSE_BEFORE = {1: 5.5, 2: 0.3, 3: 0.3, 5: 0.3, 7: 0.3, 8: 5.5, 9: 0.3, 12: 0.3, 13: 0.3}
# scene id -> index of its first line (scenes run back to back; the last ends at DURATION)
SCENE_FIRST = {"test1": 0, "name": 2, "exp": 3, "why": 5, "test2": 7, "door": 9, "brain": 12, "end": 13}
TAIL = 2.4


def clip_seconds(text):
    """length of the cached TTS clip for this line (trimmed as gen_narration does), else an estimate"""
    import gen_narration as g
    key = hashlib.sha1(f"{g.VOICE}|{g.RATE}|markup|{g.markup(g.spoken(text.replace(chr(10), ' ')))}".encode()).hexdigest()[:16]
    path = os.path.join(g.CACHE, f"{key}.wav")
    if os.path.exists(path):
        return len(g.read_wav(path)) / g.SR, True
    return len(text.replace(" ", "").replace("\n", "")) * 0.135, False


def compute():
    t, cues, real = 0.3, [], True
    for i, line in enumerate(LINES):
        d, ok = clip_seconds(line)
        real &= ok
        t += PAUSE_BEFORE.get(i, 0)
        s = round(t, 1)
        e = round(s + d + 0.25, 1)
        cues.append((s, e, line))
        t = e + 0.15
    duration = round(cues[-1][1] + TAIL)
    ids = list(SCENE_FIRST)
    scenes = {}
    for k, sid in enumerate(ids):
        start = 0.0 if k == 0 else round((cues[SCENE_FIRST[sid] - 1][1] + cues[SCENE_FIRST[sid]][0]) / 2, 2)
        scenes[sid] = start
    bounds = {sid: (scenes[sid], scenes[ids[k + 1]] if k + 1 < len(ids) else float(duration)) for k, sid in enumerate(ids)}
    return cues, duration, bounds, real


CUES, DURATION, SCENES, TIMED_FROM_TTS = compute()
C = [s for s, _, _ in CUES]       # cue start times, for gen_hf.py
CE = [e for _, e, _ in CUES]      # cue end times


def build():
    for (s, e, _), nxt in zip(CUES, CUES[1:] + [(DURATION, 0, "")]):
        assert s < e <= nxt[0], (s, e)
    data = {"duration": DURATION, "cues": [{"start": s, "end": e, "text": t} for s, e, t in CUES]}
    with open(os.path.join(ROOT, "manifest.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    return data


if __name__ == "__main__":
    d = build()
    print(len(d["cues"]), "cues,", DURATION, "s,", "timed from TTS" if TIMED_FROM_TTS else "ESTIMATED (no TTS yet)")
    for s, e, t in CUES:
        print(f"{s:5.1f} {e:5.1f}  {t.replace(chr(10), ' / ')}")
    print(SCENES)
