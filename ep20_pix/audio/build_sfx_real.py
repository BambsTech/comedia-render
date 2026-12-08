import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 25.6
W = real("whoosh_fast", fade=0.01)
tl = Timeline(END)
tl.add(0.15, real("notif_pop", fade=0.01), -18)           # PIX sent
tl.add(0.6, real("gasp_m", fade=0.01), -24)
tl.add(1.5, real("notif_pop", fade=0.01), -20)            # lands on Maria's phone
for t in (2.4, 2.7, 3.0, 3.3): tl.add(t, pop(), -26)     # typing
tl.add(4.6, real("bubble", fade=0.01), -24)               # visualizado
tl.add(5.32, real("drum_tap", fade=0.01), -18)            # Erro.
tl.bed(6.04, 9.04, real("traffic", 5.0, 3.0), -30)
tl.add(6.3, real("walk_fast", 0.0, 0.8), -28)
for t in (9.3, 9.7, 10.1): tl.add(t, pop(), -26)
tl.add(10.8, real("notif_pop", fade=0.01), -20)
for k, t in enumerate((12.2, 12.55, 12.9, 13.25)): tl.add(t, real("notif_pop", fade=0.01), -22 - k)
tl.add(14.0, real("walk_stones", 0.0, 0.8), -26)
tl.add(15.0, real("knock", fade=0.02), -22)
tl.add(17.6, real("squeak_rubber", 0.0, 0.4), -26)
tl.add(18.3, real("whoosh_cine", fade=0.02), -20)
tl.bed(18.6, 22.84, real("street", 0.0, 4.3), -26)
tl.add(22.0, real("gasp_f", fade=0.01), -24)
for k, t in enumerate((23.0, 23.4, 23.8, 24.2, 24.5)): tl.add(t, real("notif_pop", fade=0.01), -22 - k)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
