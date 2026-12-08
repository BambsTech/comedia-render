import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
tl=Timeline(31.4)
W=real("whoosh_fast",fade=0.01)
for c in (6.02, 12.10, 17.30, 22.22): tl.add(c-0.65,W,-15)
tl.add(0.25,real("heart_pop",fade=0.01),-4)                 # the like lands on the 2014 photo
tl.add(3.45,real("notif_pop",fade=0.01),-6)                 # lock screen
tl.add(7.6,real("notif_pop",fade=0.01),-9); tl.add(9.5,real("notif_pop",fade=0.01),-6)
tl.bed(12.10,17.30,real("campfire",0,5.2),-13)              # candles at the altar
tl.add(14.75,real("heart_pop",fade=0.01),-8)
for t in (17.6,18.9,20.2,21.2): tl.add(t,real("heart_pop",fade=0.01),-9)
tl.bed(22.22,24.84,real("walk_stones",0,2.62),-10); tl.bed(22.22,31.4,real("crickets",0,9.18),-17)
for t in (26.75,27.15,28.4,28.8): tl.add(t,real("drum_tap",fade=0.01),-12)   # two taps on the forehead
tl.write("sfx_real.wav",reverb=0.0); print("ok")
