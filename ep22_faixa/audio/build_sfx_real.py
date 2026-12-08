import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 28.65
def horn(d=0.5):
    t = np.arange(int(d*SR))/SR; x = np.sign(np.sin(2*np.pi*420*t))*.5 + np.sign(np.sin(2*np.pi*520*t))*.5
    return norm(bandpass(x, 300, 3000) * np.minimum(1, t/0.02) * np.minimum(1, (d-t)/0.05), 0.6)
def beep(n=4, gap=0.5):
    out = np.zeros(int((n*gap)*SR)); t = np.arange(int(0.25*SR))/SR
    b = np.sin(2*np.pi*1400*t) * np.minimum(1, (0.25-t)/0.02)
    for i in range(n): out[int(i*gap*SR):int(i*gap*SR)+len(b)] += b
    return norm(out, 0.5)
tl = Timeline(END); tl.room(-50)
tl.bed(0, 21.7, real("traffic", 0, 21.7), -26)             # street all day
tl.add(0.55, real("body_fall", fade=0.01), -10)            # trip
tl.add(0.9, horn(0.35), -18)
tl.add(2.3, real("laugh_man", 0, 2.0), -14)               # driver laughs
tl.steps(4.3, 6.6, rate=0.28, gain_db=-18)                 # corridinha
tl.add(6.62, real("drum_tap", fade=0.01), -18)             # Erro.
tl.add(8.4, real("laugh_man", 1.0, 2.0), -16)
tl.add(12.4, whoosh(0.3), -26)                              # volte
tl.add(13.9, real("body_fall", fade=0.01), -11)             # tropece de novo (hood)
tl.add(14.3, horn(0.6), -16)
tl.add(16.0, pop(), -26)                                    # olhos
tl.add(19.0, horn(0.3), -22); tl.add(19.5, horn(0.8), -20)  # honking at him in the road
tl.add(20.2, pop(), -28)                                    # light changes
tl.add(20.6, glow_hum(1.1), -28)
tl.bed(21.7, END, real("crickets", 2.0, 7.0), -28)          # night
tl.add(21.8, car_engine(2.0), -24)
tl.steps(22.0, 23.7, rate=0.5, gain_db=-24)
tl.add(26.3, car_engine(1.0), -24)
tl.add(26.9, beep(3, 0.55), -22)                            # reverse beeps
tl.write("sfx_real.wav", reverb=0.08); print("ok")
