# Synthesised batucada loop (ours, free): surdo, caixa, tamborim, agogô, chocalho. ~104 bpm samba, 2/4.
import numpy as np, wave
SR = 44100; BPM = 104; beat = 60 / BPM; bar = 2 * beat; BARS = 6
N = int(SR * bar * BARS); out = np.zeros(N)
rng = np.random.default_rng(3)
def add(t, sig, g):
    i = int(t * SR); j = min(N, i + len(sig)); out[i:j] += g * sig[: j - i]
def surdo(f=62, d=0.45, mute=False):
    t = np.arange(int(SR * d)) / SR; env = np.exp(-t * (14 if mute else 6))
    return np.sin(2 * np.pi * (f + 30 * np.exp(-t * 30)) * t) * env
def caixa(d=0.08):
    t = np.arange(int(SR * d)) / SR; return rng.standard_normal(len(t)) * np.exp(-t * 55) * 0.6 + np.sin(2*np.pi*190*t)*np.exp(-t*60)*0.3
def tamborim(d=0.06):
    t = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * 760 * t) * 0.6 + rng.standard_normal(len(t)) * 0.4) * np.exp(-t * 70)
def agogo(f, d=0.2):
    t = np.arange(int(SR * d)) / SR; return (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*f*2.76*t)) * np.exp(-t * 14)
def shaker(d=0.05):
    t = np.arange(int(SR * d)) / SR; n = rng.standard_normal(len(t)); n = np.diff(np.concatenate([[0], n])); return n * np.exp(-t * 60)
s16 = beat / 4
for b in range(BARS):
    t0 = b * bar
    add(t0, surdo(70, mute=True), 0.55); add(t0 + beat, surdo(58), 1.0)           # surdo: 1 muted, 2 open
    add(t0 + beat + 3 * s16, surdo(70, 0.2, True), 0.35)
    for k in range(8):                                                             # caixa 16ths with accents
        add(t0 + k * s16, caixa(), 0.5 if k in (0, 3, 6) else 0.22)
        add(t0 + k * s16, shaker(), 0.18 + (0.1 if k % 2 else 0))
    for k in (0, 2, 3, 5, 6) if b % 2 == 0 else (1, 2, 4, 5, 7):                    # tamborim telecoteco
        add(t0 + k * s16, tamborim(), 0.45)
    for k, f in ((0, 880), (2, 660), (3, 660), (5, 880), (6, 660)):                 # agogô
        add(t0 + k * s16, agogo(f), 0.18)
out /= np.max(np.abs(out)) * 1.15
w = wave.open("samba_loop.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close(); print("samba_loop.wav", round(N / SR, 2), "s")
