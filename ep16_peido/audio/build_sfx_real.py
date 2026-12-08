import sys; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
import numpy as np
END = 25.80
def fart(d=0.55, f0=85, seed=0):
    r = np.random.default_rng(seed); t = np.arange(int(d * SR)) / SR
    f = f0 * (1 + 0.25 * np.sin(2 * np.pi * r.uniform(5, 9) * t)) * (1 - 0.3 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.mod(ph, 2 * np.pi) / np.pi - 1) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * r.uniform(18, 28) * t)))
    x += 0.3 * bandpass(r.standard_normal(len(t)), 80, 600)
    env = np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.12) ** 1.5
    return norm(bandpass(x * env, 50, 1800))
def grunt(d=0.9):
    t = np.arange(int(d * SR)) / SR; f = 140 + 30 * np.sin(2 * np.pi * 3 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(k * ph) / k for k in range(1, 9))
    return norm(bandpass(x * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2), 150, 2500))
tl = Timeline(END)
tl.bed(0.0, 19.52, real("mall_crowd", 2.0, 20.0), -32)
for i, (t, d, f) in enumerate([(0.1, 0.9, 80), (10.8, 0.5, 90), (12.35, 0.6, 75), (14.2, 0.4, 100), (15.0, 0.45, 70), (15.8, 0.4, 95),
                               (16.8, 0.35, 85), (17.7, 0.35, 92), (18.55, 0.4, 78), (22.8, 0.25, 110), (23.1, 0.25, 95), (23.4, 0.3, 82), (24.1, 1.0, 70)]):
    tl.add(t, fart(d, f, i), -13)
tl.add(12.5, grunt(1.1), -15)
tl.add(3.55, real("cough_man", fade=0.02), -15)
tl.add(5.0, real("gasp_f", fade=0.02), -21)
W = real("whoosh_fast", fade=0.01)
for c in (9.96, 13.79, 16.72, 17.64, 18.46, 19.52): tl.add(c - 0.3, W, -20)
tl.bed(19.52, 23.87, real("restaurant", 10.0, 5.0), -28)
tl.add(19.6, real("bday_cheer", fade=0.05), -20)
tl.add(23.6, real("gasp_m", fade=0.02), -21)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
