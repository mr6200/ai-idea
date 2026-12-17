"""Mix the soundtrack of the Stroop Short (48 kHz stereo WAV): narration + earshot music bed + earshot sound effects on the visible actions.

Sounds come from earshot (`earshot make --sound <design id>`, rendered into sfx/ by build_all.sh); every event below is
tied to a reveal in gen_hf.py (absolute seconds). The bed (bed/playful, a seamless 16 s loop) sits low under the voice.
"""
import os

import numpy as np
import soundfile as sf
import soxr

from timeline import DURATION

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = 48000

# (file, absolute second, gain dB). Whooshes start before the cut so their peak (about 0.7 s in) lands on it.
CUTS = (6.4, 12.3, 17.6, 25.2, 31.3, 41.6, 44.8, 50.2)
ITEMS = ([9.3 + 0.42 * i for i in range(6)] + [14.7 + 0.42 * i for i in range(6)]
         + [20.6 + 0.62 * i for i in range(6)] + [47.2 + 0.42 * i for i in range(6)])
TICKS = [20.6 + 0.5 * i for i in range(9)] + [47.2 + 0.5 * i for i in range(6)]  # stopwatch while the timer drains
EVENTS = ([("whoosh", t - 0.7, -14) for t in CUTS]
          + [("click", t, -13) for t in ITEMS]                                       # each square / word appears
          + [("stopwatch", t, -20) for t in TICKS]
          + [("reveal", 27.1, -10), ("wrong", 36.25, -9), ("pop", 38.6, -9), ("pop", 41.8, -9),
             ("reveal", 53.0, -10)]
          + [("click", 53.8, -12), ("click", 54.2, -12)])                           # subscribe taps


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
