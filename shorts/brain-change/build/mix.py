"""Mix the soundtrack of the change-blindness Short (48 kHz stereo WAV): narration + earshot music bed + earshot sound effects on the visible actions.

Sounds come from earshot (`earshot make --sound <design id>`, rendered into sfx/ by build_all.sh); every event below is
tied to a reveal in gen_hf.py (absolute seconds). The bed (bed/playful, a seamless 16 s loop) sits low under the voice.
"""
import os

import numpy as np
import soundfile as sf
import soxr

from timeline import C, CE, DURATION, SCENES

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 48000

# (file, absolute second, gain dB). Whooshes start before the cut so their peak (about 0.7 s in) lands on it.
CUTS = [start for start, _ in list(SCENES.values())[1:]]
ST = {sid: start for sid, (start, _) in SCENES.items()}


def secs(t0, t1):
    """stopwatch ticks once a second while the viewer searches the flicker"""
    return [t0 + k for k in range(int(t1 - t0))]


S1 = (ST["test1"] + 0.35, C[1])
S2 = (C[7] + 1.7, C[8])
DOOR = C[10] + 1.0          # door starts crossing (gen_hf.py scene_door)
EVENTS = ([("whoosh", t - 0.7, -14) for t in CUTS]
          + [("stopwatch", t, -12) for t in secs(*S1) + secs(*S2)]
          # answers: ring + zoom, the A/B toggles, the stamp
          + [("reveal", C[1], -9), ("correct", C[1] + 0.35, -11), ("pop", C[1] + 1.0, -10)]
          + [("reveal", C[8], -9), ("correct", C[8] + 0.35, -11), ("pop", C[8] + 1.0, -10), ("pop", ST["test2"] + 0.15, -10)]
          + [("tick", C[i] + d, -14) for i in (1, 8) for d in (1.6, 2.2, 2.8)]
          # 변화맹 title: letters drop, slash through the eye
          + [("pop", C[2] + 0.9 + 0.12 * k, -12) for k in range(3)] + [("wrong", C[2] + 1.5, -12)]
          # 1997 experiment: chip, three cards, the long bar grows
          + [("pop", ST["exp"] + 0.2, -11)] + [("pop", C[3] + 0.8 + 0.35 * k, -12) for k in range(3)]
          + [("pop", C[4] + 0.3, -12), ("rise", C[4] + 1.1, -12), ("pop", C[4] + 2.2, -10)]
          # why: A<->B switches ping (no blank), then blank flashes
          + [("tick", C[5] + 0.3 + 0.8 * k, -13) for k in range(4)] + [("tick", C[6] + 0.2 + 0.9 * k, -16) for k in range(3)]
          # door study: chip, the door sliding past, the faces, eight people turning pink
          + [("pop", C[9] + 1.5, -11), ("whoosh", DOOR + 0.2, -6), ("pop", C[11] + 0.1, -11), ("pop", C[11] + 0.5, -11)]
          + [("tick", C[11] + 2.4 + 0.12 * n, -14) for n in range(8)]
          # attention spotlight moves, chip
          + [("whoosh", ST["brain"] + 1.3 - 0.5, -18), ("whoosh", ST["brain"] + 2.5 - 0.5, -18), ("pop", C[12] + 1.6, -11)]
          + [("reveal", ST["end"] + 0.3, -10), ("pop", ST["end"] + 0.8, -11), ("click", ST["end"] + 1.6, -12), ("click", ST["end"] + 1.85, -12)])


def load(name):
    x, sr = sf.read(os.path.join(ROOT, "sfx", name + ".wav"), always_2d=True)
    if sr != SR:
        x = soxr.resample(x, sr, SR)
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


def db(v):
    return 10 ** (v / 20)


def main():
    n = int(DURATION * SR)
    out = np.zeros((n, 2))
    # music bed, looped, low under the voice, fading in and out
    bed = load("bed")
    reps = int(np.ceil(n / len(bed)))
    bed = np.tile(bed, (reps, 1))[:n] * db(-13)
    env = np.ones(n)
    fi, fo = int(0.8 * SR), int(2.5 * SR)
    env[:fi] = np.linspace(0, 1, fi)
    env[-fo:] = np.linspace(1, 0, fo)
    # no voice while the viewer searches the flicker: lift the bed there (+5 dB, short ramps)
    for t0, t1 in (S1, S2):
        g = np.ones(n)
        i0, i1, rp = max(int(t0 * SR), int(0.4 * SR)), int(t1 * SR), int(0.4 * SR)
        g[i0:i1] = db(5)
        g[i0 - rp:i0] = np.linspace(1, db(5), rp)
        g[i1:i1 + rp] = np.linspace(db(5), 1, rp)
        env *= g
    out += bed * env[:, None]
    # voice
    v, sr = sf.read(os.path.join(ROOT, "narration.wav"), always_2d=True)
    assert sr == SR
    v = v[:n, :1] if v.shape[1] else v
    out[:len(v)] += np.repeat(v, 2, axis=1)
    # effects
    for name, t, g in EVENTS:
        x = load(name) * db(g)
        s = int(max(0, t) * SR)
        e = min(n, s + len(x))
        out[s:e] += x[:e - s]
    peak = np.max(np.abs(out))
    out *= 0.89 / peak
    sf.write(os.path.join(ROOT, "audio.wav"), out, SR, subtype="PCM_16")
    print(f"audio.wav {DURATION} s, {len(EVENTS)} effects, peak scaled from {peak:.2f}")


if __name__ == "__main__":
    main()
