import sys; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
import numpy as np
END = 25.6
def clippers(d=1.5):
    t = np.arange(int(d * SR)) / SR
    x = np.sign(np.sin(2 * np.pi * 120 * t)) * 0.4 + 0.3 * bandpass(np.random.default_rng(2).standard_normal(len(t)), 2000, 6000)
    return norm(x * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.1))
tl = Timeline(END)
tl.bed(0.0, 13.91, real("restaurant", 40.0, 14.0), -36)
tl.add(0.1, clippers(1.0), -26)
tl.add(4.9, real("notif_pop", fade=0.01), -20)
tl.add(6.9, clippers(1.4), -22)
W = real("whoosh_fast", fade=0.01)
for c in (9.9, 13.91, 17.8, 19.46, 21.94, 22.87): tl.add(c - 0.3, W, -20)
tl.add(12.0, real("doorbell", fade=0.02), -24)
tl.add(14.0, real("leaves", fade=0.02), -20)
tl.add(16.0, real("marker", fade=0.02), -24)
tl.bed(17.8, 22.87, real("traffic", 5.0, 5.1), -28)
tl.add(22.0, real("old_phone_ring", fade=0.02), -40)
tl.add(23.0, real("bday_cheer", fade=0.05), -22)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
