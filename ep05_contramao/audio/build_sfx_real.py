import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
tl=Timeline(29.6)
C=[0,1.8,3.7,6.0,7.35,9.9,11.25,13.1,14.6,16.75,18.35,20.05,22.6,24.45,25.35,26.9,29.6]
W=real("whoosh_fast",fade=0.01)
for c in C[3:15]: tl.add(c-0.65,W,-13)                       # whoosh peak lands ON each cut
# day street: ambience + footsteps
tl.bed(0,11.25,real("street",3,11.25),-20)
tl.bed(0,11.25,real("walk_stones",0,11.25),-8)
tl.add(3.75,real("dish",fade=0.01)[:int(0.25*SR)],-22)       # phone tap
tl.add(6.0,real("gasp_m",fade=0.02),-12)                     # 'Isso é um ERRO'
# hedge: big leaf crash as he goes through
tl.bed(11.25,13.1,real("walk_stones",4,1.85),-10)
tl.add(13.0,real("leaves",fade=0.01),0); tl.add(13.35,real("leaves_step",fade=0.01),-2); tl.add(13.8,real("leaves",fade=0.01),-4)
# family dinner: room chatter, plate, gasps
tl.bed(14.6,16.75,real("restaurant",30,2.15),-10)
tl.add(14.75,real("dish",fade=0.01),-6)
tl.add(15.0,real("gasp_f",fade=0.02),-6); tl.add(15.2,real("gasp_f2",fade=0.02),-8); tl.add(15.35,real("gasp_m",fade=0.02),-9)
# sea: splash in, waves; underwater: muffled + bubbles
tl.add(16.75-0.5,real("sea_splash",fade=0.01),-2); tl.bed(16.75,18.35,real("sea_waves",5,1.6),-9)
tl.bed(18.35,20.05,real("underwater",0,1.7),-4)
for t in (18.45,18.8,19.2,19.5,19.85): tl.add(t,real("bubble",fade=0.01),-8)
# desert + planet: wind
tl.bed(20.05,24.45,real("wind",8,4.4),-8)
tl.add(22.6-1.04,real("whoosh_cine",fade=0.01),-6)
# back on the street, soaking wet
tl.bed(24.45,29.6,real("street",20,5.15),-20)
tl.bed(24.45,29.6,real("walk_stones",7,5.15),-7)
tl.add(24.5,real("bubble",fade=0.01),-12); tl.add(25.4,real("gasp_m",fade=0.02),-14)
tl.write("sfx_real.wav",reverb=0.0); print("ok")
