import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
tl=Timeline(30.8)
tl.room(-50)
tl.steps(0.0,2.2,0.46,-20); tl.steps(8.0,10.2,0.5,-18); tl.steps(16.6,19.1,0.52,-19)
tl.bed(10.2,19.1,cricket_night(9),-30)                # night: lamppost + walk home
tl.add(1.15,pop(),-20)                                 # his wave goes up
tl.add(4.0,whoosh(0.35),-22)                           # hand to the hair
for c in (11.5,16.6,22.2): tl.add(c-0.35,whoosh(0.5),-17)   # Primeiro / Segundo / Terceiro
tl.add(13.6,whoosh(0.4,up=False),-22)                  # top-down cut
tl.bed(19.1,22.2,chew(3.1),-26)                        # Jefferson eating
for t in (19.5,20.6,21.4): tl.add(t,pop(),-22)         # faces pop into windows
tl.bed(22.2,30.8,crowd_murmur(8.6),-34)                # church
tl.add(26.3,gasp(1.0),-21)                             # he stands up
tl.add(27.4,glow_hum(1.4),-20)                         # glowing eyes
tl.add(29.8,pop(),-20)                                 # groom waves back
tl.write("sfx_v2.wav",reverb=0.15)
print("ok")
