import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 31.55
def siren_blip(d=0.6):
    t = np.arange(int(d * SR)) / SR; f = 700 + 500 * np.sin(2 * np.pi * 3 * t)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, (d - t) / 0.1), 0.5)
def pat_snd():
    t = np.arange(int(0.08 * SR)) / SR
    return norm(bandpass(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t * 70), 0.6)
tl = Timeline(END); tl.room(-50)
tl.bed(0, 23.55, real("crickets", 2.0, 23.6), -32); tl.add(0, car_engine(23.5), -34)
tl.add(0.05, siren_blip(0.5), -22)
def pats(a, b, rate):
    t = a
    while t < b: tl.add(t, pat_snd(), -24); t += rate
pats(0.1, 3.2, 0.33)
for k in range(6): tl.add(3.5 + k * 0.35, real("marker", 0, 0.25), -26)   # papers rustle
tl.add(6.85, real("drum_tap", fade=0.01), -18)                            # Erro.
tl.add(8.3, real("throat_clear"), -22)
tl.add(11.5, siren_blip(0.4), -26)
pats(12.8, 17.4, 0.55)
tl.add(17.6, car_engine(2.5), -22); tl.add(19.8, real("door_lock", fade=0.01), -28)
for t in (20.5, 21.45, 22.4): tl.add(t, whoosh(0.18), -28); pats(t + 0.1, t + 0.9, 0.3)
tl.bed(23.55, 28.4, real("restaurant", 0, 4.9), -28)
pats(26.3, 28.3, 0.45); tl.add(27.6, real("cough_man"), -24)
tl.add(28.4, car_engine(3.0), -20)
for t in (28.9, 29.9, 30.7): tl.add(t, real("body_fall", fade=0.01), -24)   # stall lurches
tl.write("sfx_real.wav", reverb=0.08); print("ok")
