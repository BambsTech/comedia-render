import sys, wave, numpy as np; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 26.65
tl = Timeline(END)
w = wave.open("/Users/mattbamber/Work/comedia-br/assets/sfx_real/samba_loop.wav"); sb = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
tl.bed(0.0, 22.35, real("mall_crowd", 2.0, 22.5), -22)               # mall ambience
tl.bed(1.28, 3.2, real("walk_fast", 0.5, 2.0), -18)                  # both walk off
tl.bed(12.3, 16.05, real("walk_fast", 3.0, 3.8), -14)                # steps in sync
W = real("whoosh_fast", fade=0.01)
for c in (10.85, 16.05, 20.2, 22.35): tl.add(c - 0.6, W, -18)
tl.bed(22.35, END, np.tile(sb, 2), -8)                              # SAMBA
tl.bed(22.35, END, real("mall_crowd", 25.0, 4.5), -26)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
