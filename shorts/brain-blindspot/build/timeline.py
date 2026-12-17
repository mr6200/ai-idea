"""Timeline of the blind-spot Short (뇌의 비밀 3화): narration lines -> cue times -> scene slots.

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
    "당신 눈에는 안 보이는 구멍이 있어요.\n지금 찾아볼게요",
    "휴대폰을 얼굴에서\n한 뼘쯤 떨어뜨리고",
    "왼쪽 눈을 감고,\n오른쪽 눈으로 십자만 보세요",
    "그대로 화면을\n천천히 앞뒤로 움직여 보세요",
    "어느 순간,\n오른쪽 점이 사라지죠?",
    "거기가 바로 맹점이에요",
    "시신경이 눈을 빠져나가는 자리엔\n빛을 느끼는 세포가 없거든요",
    "크기는 보름달 열 개를\n나란히 놓은 만큼이에요",
    "그런데 왜 평소엔 몰랐을까요?",
    "두 눈이 서로의 구멍을 가려 주고,\n뇌가 주변 모습으로\n빈칸을 채우거든요",
    "이번엔 끊어진 선이에요.\n똑같이 해 보세요",
    "끊긴 자리가 이어져 보이죠?\n뇌가 그려 넣은 거예요",
    "1660년대 프랑스 과학자\n마리오트가 처음 알아냈어요",
    "재밌게도 문어 눈에는\n맹점이 없어요",
    "신경이 빛 세포 뒤로 지나가서\n구멍이 생기지 않거든요",
    "더 많은 뇌의 비밀이 궁금하다면\n구독해 주세요",
]
# extra silence before a line (seconds): time for the viewer to try the test, and breaths at scene changes
PAUSE_BEFORE = {4: 5.0, 6: 0.3, 8: 0.3, 10: 0.3, 11: 4.5, 12: 0.3, 13: 0.3, 15: 0.3}
# scene id -> index of its first line (scenes run back to back; the last ends at DURATION)
SCENE_FIRST = {"test1": 0, "eye": 6, "why": 8, "test2": 10, "hist": 12, "octo": 13, "end": 15}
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
