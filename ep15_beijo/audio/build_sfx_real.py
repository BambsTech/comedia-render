import sys; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 27.88
tl = Timeline(END)
tl.bed(0.0, 13.95, real("mall_crowd", 2.0, 14.0), -30)
tl.add(1.35, real("squeak_rubber", fade=0.01), -16)
tl.add(3.0, real("throat_clear", fade=0.02), -19)
W = real("whoosh_fast", fade=0.01)
for c in (7.31, 13.95, 17.34, 18.2, 19.04): tl.add(c - 0.35, W, -19)
for t in (12.3, 16.7, 17.6, 18.45, 23.3): tl.add(t, real("heart_pop", fade=0.01), -17)
tl.bed(19.04, END, real("restaurant", 10.0, 9.0), -28)
tl.add(24.9, real("gasp_f", fade=0.02), -22)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
