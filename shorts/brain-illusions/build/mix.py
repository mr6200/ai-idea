"""Mix the soundtrack (48 kHz stereo WAV): narration + earshot music bed + earshot sound effects on the visible actions.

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
CUTS = (11.9, 19.0, 26.0, 29.3, 39.3, 43.3, 47.1)
EVENTS = ([("whoosh", t - 0.7, -14) for t in CUTS]
          + [("tick", 5.9, -12), ("tick", 23.6, -12), ("tick", 27.2, -12)]           # guides / the bar drawn
          + [("correct", t, -10) for t in (7.1, 17.9, 24.6, 28.0)]                  # 「같은 …!」 stamps
          + [("wrong", 31.0, -11), ("wrong", 44.7, -11)]                            # camera crossed out, 「고장?」 struck
          + [("pop", t, -9) for t in (33.4, 33.95, 34.7, 36.5, 37.7, 40.1)]         # chips, notes, 「동물도 속는다!」
          + [("reveal", 35.4, -10), ("reveal", 45.2, -10)]                          # 「짐작해서 완성!」, 「지름길」
          + [("click", 48.3, -12), ("click", 48.7, -12)])                           # subscribe taps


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
