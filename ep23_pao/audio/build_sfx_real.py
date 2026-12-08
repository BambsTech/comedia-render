import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 29.55
tl = Timeline(END); tl.room(-50)
tl.bed(0, 0.95, real("restaurant", 0, 1.2), -24)            # busy padaria chatter...
tl.bed(0.6, 21.0, real("cutlery", 0, 20.4), -34)
tl.add(0.95, whoosh(0.35), -20)                              # ...everyone spins round: silence
tl.add(1.1, real("gasp_f", fade=0.01), -18)
tl.add(1.9, pop(), -22)                                       # the upside-down smile
tl.add(7.4, real("drum_tap", fade=0.01), -18)                 # Erro.
tl.add(9.1, real("dish", fade=0.01), -20)                     # pão drops from the tongs
tl.add(10.95, real("throat_clear"), -24)
tl.add(12.3, whoosh(0.25), -28)                               # arm up again
tl.add(13.4, pop(), -26)
tl.steps(15.8, 17.9, rate=0.5, gain_db=-22)                   # walks back in
tl.add(16.0, real("doorbell"), -26)
for t in (18.1, 19.05, 20.0): tl.add(t, whoosh(0.18), -28); tl.add(t + 0.35, pop(), -26)
tl.bed(21.0, 26.8, real("bday_cheer", 0, 5.8), -22)          # parabéns
tl.add(24.55, whoosh(0.25), -24)                              # levante a mão
tl.add(26.2, real("gasp_m", fade=0.01), -18)
tl.add(26.9, real("laugh_man", 0, 1.8), -24)
tl.write("sfx_real.wav", reverb=0.08); print("ok")
