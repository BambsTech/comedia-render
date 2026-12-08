import sys, wave, numpy as np; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 27.22
tl = Timeline(END)
w = wave.open("/Users/mattbamber/Work/comedia-br/assets/sfx_real/samba_loop.wav"); sb = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
tl.bed(0.0, 15.37, real("restaurant", 5.0, 15.5), -30)              # office murmur
tl.add(1.85, real("walk_fast", 0.5, 1.0, fade=0.05), -20)          # Jefferson walks in
tl.add(2.85, real("cough_man", fade=0.01), -9)                      # the cough
tl.add(4.3, real("throat_clear", fade=0.01), -15)
W = real("whoosh_fast", fade=0.01)
for c in (8.63, 15.37, 20.03): tl.add(c - 0.6, W, -18)
tl.bed(10.2, 12.3, sb, -11)                                         # "não pare": samba
tl.bed(15.37, END, real("crickets", 2.0, 12.0), -24)                # night
tl.bed(20.03, 22.07, real("walk_stones", 1.0, 2.1), -16)            # following him home
tl.add(22.1, real("door_lock", fade=0.02), -15)                     # bedroom door
tl.write("sfx_real.wav", reverb=0.0); print("ok")
