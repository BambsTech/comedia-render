import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 27.3
def ding(): 
    t = np.arange(int(1.2 * SR)) / SR
    return norm((np.sin(2*np.pi*1318*t) + 0.5*np.sin(2*np.pi*2637*t)) * np.exp(-t*3.5), 0.5)
def doors(d=1.0):
    return norm(bandpass(rng.standard_normal(int(d*SR)), 120, 900) * np.hanning(int(d*SR)), 0.5)
tl = Timeline(END); tl.room(-50)
tl.add(0.0, real("walk_fast", 0, 2.6), -20)                 # neighbour running
tl.add(0.2, doors(1.4), -18); tl.add(1.7, real("knock", fade=0.01), -16)   # doors shut on him
tl.add(7.4, real("drum_tap", fade=0.01), -18)               # Erro.
tl.add(8.5, ding(), -24)
for t in (12.7, 13.6): tl.add(t, real("notif_pop"), -24)    # button press
for t in (17.7, 18.55, 19.3): tl.add(t, doors(0.9), -22); tl.add(t + 0.75, real("knock", fade=0.01), -22)
tl.bed(20.7, 25.1, real("restaurant", 0, 4.5), -28)         # condo meeting murmur
tl.add(24.5, real("notif_pop"), -18); tl.add(24.6, real("gasp_f"), -22)
tl.add(25.2, real("bus_door", 0, 1.5), -24)                 # moving truck doors
tl.add(26.6, ding(), -24)
tl.write("sfx_real.wav", reverb=0.08); print("ok")
