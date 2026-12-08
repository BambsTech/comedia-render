import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
tl=Timeline(26.8)
tl.bed(0,10.5,real("street",3,10.5),-24)
tl.add(0.0,real("bus_pass",0,3.2),-3)                 # roar peaks right on the pass cut (1.62)
tl.add(3.1,real("leaves",0,1.2),-20)                  # shirt/arm swish into the stretch
tl.bed(7.1,9.1,real("bus_interior",2,2.0),-14)        # driver shot
for c in (10.5,12.9,14.2,18.9): tl.add(c-0.12,real("swoosh"),-16)
tl.bed(14.2,17.8,real("walk_fast",1,3.6),-10)          # the run
tl.add(14.2,real("bus_depart",1.6,4.2),-8)
tl.bed(17.8,18.9,real("bus_interior",6,1.1),-12)
tl.bed(18.9,23.9,real("restaurant",10,5.0),-16)
tl.add(19.0,real("bday_cheer",0,4.9),-9)
tl.add(23.9,whoosh(0.3,up=False),-20); tl.add(23.95,glow_hum(1.5),-20)   # freeze beat: room goes silent
tl.add(25.4,real("bus_door",0,1.4),-10)               # driver raises his hand: pshhh
tl.write("sfx_real.wav",reverb=0.0); print("ok")
