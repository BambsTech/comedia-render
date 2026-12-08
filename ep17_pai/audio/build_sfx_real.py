import sys; sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 25.6
tl = Timeline(END)
tl.bed(0.0, 10.39, real("restaurant", 30.0, 10.5), -36)            # quiet office murmur
tl.add(1.15, real("gasp_f", fade=0.02), -24)                       # "pai" -> the table reacts
tl.add(2.7, real("cough_man", fade=0.02), -15)
tl.add(3.6, real("notif_pop", fade=0.01), -22)                     # slide click
W = real("whoosh_fast", fade=0.01)
for c in (9.33, 13.43, 17.35, 19.07, 21.01, 23.11): tl.add(c - 0.3, W, -20)
tl.bed(10.39, 13.43, real("traffic", 5.0, 3.1), -30)
tl.add(12.1, car_engine(1.2), -26)
tl.bed(13.43, 15.03, real("street", 3.0, 1.7), -32)
tl.add(13.6, real("doorbell", fade=0.02), -20)
tl.add(16.45, real("marker", fade=0.02), -22)
tl.add(17.7, real("drum_tap", fade=0.01), -12)                     # VENDIDO stamp
tl.add(18.2, real("drum_tap", fade=0.01), -14)
tl.bed(19.07, 23.11, real("street", 8.0, 4.1), -30)
tl.add(20.2, real("body_fall", fade=0.02), -16)                    # sign lands
tl.add(21.1, real("bday_cheer", fade=0.05), -18)
tl.bed(23.11, END, real("restaurant", 50.0, 2.6), -36)
tl.write("sfx_real.wav", reverb=0.0); print("ok")
