import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
C=[0,1.38,3.88,6.32,7.70,9.98,11.58,13.54,14.96,16.10,19.58,20.92,23.82,26.20,28.5]
tl=Timeline(28.5)
W=real("whoosh_fast",fade=0.01)
for c in (6.32, 11.58, 16.10, 20.92): tl.add(c-0.65,W,-15)
tl.add(0.35,real("cutlery",fade=0.01),-14); tl.add(1.9,real("cutlery",fade=0.01),-16)
tl.bed(2.5,3.88,real("crickets",0,1.4),-14)              # nobody laughs
tl.add(3.92,real("laugh_man",fade=0.01),-5); tl.add(5.0,real("laugh_man",fade=0.01),-8)
tl.add(7.95,real("sip",fade=0.01),-8)
tl.bed(11.58,13.54,real("walk_stones",0,1.96),-11)
tl.add(13.62,real("door_lock",1.7,1.3),-5)               # key turns
tl.add(14.25,real("slurp",0.3,1.2),-4)                   # down the hatch
for t in (16.7,17.5,18.5): tl.add(t,real("marker",fade=0.01),-8)
tl.bed(19.58,20.92,real("crickets",1,1.34),-15)
tl.bed(20.92,26.2,real("clock_pendulum",2,5.28),-9)      # ten years
tl.bed(23.82,28.5,real("crickets",3,4.68),-18)
tl.write("sfx_real.wav",reverb=0.0); print("ok")
