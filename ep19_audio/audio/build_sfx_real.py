import sys, subprocess
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
import numpy as np
END = 25.6
def load(path):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(float) / 32768
    f = int(0.03 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); return x
tl = Timeline(END)
W = real("whoosh_fast", fade=0.01)
tl.add(2.05, real("notif_pop", fade=0.01), -18)                       # audio lands in the group
for t in (3.25, 3.55, 3.85): tl.add(t, pop(), -24)                     # thumb jabs
tl.add(4.35, real("swoosh", fade=0.01), -20)                           # apagar para todos
tl.add(4.75, W, -22)
tl.add(6.26, real("drum_tap", fade=0.01), -18)                         # Erro.
tl.add(7.2, load("vo_2x.wav"), -26)                                    # the tia hears it at 2x
tl.bed(8.88, 10.56, real("traffic", 5.0, 1.8), -30)
tl.add(10.7, real("bubble", fade=0.01), -24)                           # mic on
tl.add(12.6, real("clock_pendulum", 0.0, 1.7), -26)
tl.add(14.3, real("walk_stones", 0.0, 0.95), -26)
tl.add(15.3, real("doorbell", fade=0.02), -24)
tl.add(17.25, W, -22)
tl.add(18.2, real("whoosh_cine", fade=0.02), -20)
tl.bed(18.5, 21.4, real("mall_crowd", 2.0, 3.0), -26)                  # stadium murmur
tl.add(21.38, real("gasp_f", fade=0.01), -22)                          # intervalo: the whole stand freezes
tl.bed(22.26, 24.78, real("cutlery", 0.0, 2.6), -30)
for k, t in enumerate((22.45, 22.95, 23.4, 23.9, 24.3)): tl.add(t, real("notif_pop", fade=0.01), -24 - k)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
