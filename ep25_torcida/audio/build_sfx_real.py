import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 28.1
tl = Timeline(END); tl.room(-50)
tl.bed(0, 25.85, real("mall_crowd", 0, 25.9), -24)            # stadium crowd
tl.add(0.0, real("bday_cheer", 0, 2.2), -18)                   # his lone cheer
tl.add(1.6, real("gasp_m"), -22); tl.add(1.9, real("gasp_f"), -22)
tl.add(1.5, whoosh(0.25), -26)                                 # the stand turns
tl.add(7.2, real("drum_tap", fade=0.01), -18)                  # Erro.
for t in (8.4, 12.35, 16.9, 22.35): tl.add(t, real("swoosh"), -26)
for t in (19.05, 20.0, 21.0): tl.add(t, whoosh(0.18), -28)
tl.add(22.4, real("trombone_sad", 0, 0.0001), -90)
tl.add(25.9, real("restaurant", 0, 2.2), -30)                  # training ground murmur
tl.add(26.5, real("laugh_man"), -30)
tl.write("sfx_real.wav", reverb=0.1); print("ok")
