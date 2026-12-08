import sys; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 28.73
tl = Timeline(END)
tl.bed(0.0, 20.45, real("restaurant", 2.0, 20.6), -24)
tl.add(0.1, real("cutlery", fade=0.01), -16); tl.add(3.9, real("cutlery", fade=0.01), -14); tl.add(4.8, real("cutlery", fade=0.01), -16)
tl.add(13.4, real("dish", fade=0.01), -15)
W = real("whoosh_fast", fade=0.01)
for c in (9.91, 15.41, 20.45): tl.add(c - 0.6, W, -18)
tl.bed(15.41, 17.4, real("walk_fast", 0.5, 2.0), -18)
tl.bed(20.45, END, real("restaurant", 30.0, 8.5), -30)
tl.add(23.4, real("door_lock", fade=0.02), -16)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
