import sys, wave, numpy as np; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 26.9
tl = Timeline(END)
w = wave.open("samba_loop.wav"); sb = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
tl.bed(0.0, 18.7, real("mall_crowd", 2.0, 18.8), -22)              # mall ambience
tl.bed(18.7, 23.53, real("mall_crowd", 22.0, 4.9), -25)
tl.add(0.02, real("squeak_rubber", 0, 0.9, fade=0.01), -7)         # frame 0: the slip squeak
tl.add(1.5, real("squeak_rubber", 0.2, 0.7, fade=0.01), -11)
tl.bed(2.37, 5.87, np.tile(sb, 2), -9)                             # he turns it into a samba
W = real("whoosh_fast", fade=0.01)
for c in (9.53, 13.13, 18.7, 23.53): tl.add(c - 0.6, W, -17)
tl.add(10.95, real("squeak_rubber", 0, 0.9, fade=0.01), -8)        # slips again on purpose
tl.add(13.2, real("body_fall", fade=0.01), -12)                    # lying on the floor
tl.bed(20.4, 23.53, real("sink_drain", 3.0, 3.2), -15)             # rodo water to the drain
tl.bed(23.53, END, real("sea_waves", 0, 3.5), -12)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
