import sys; sys.path.insert(0,"/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
T=[0,2.3,3.4,4.4,5.7,7.7,8.9,10.4,11.3,12.1,12.8,14.0,15.6,17.7,18.7,19.6,20.2,23.4,26.2,28.0,29.2]
RATE={1:1.8,2:1.8,5:1.8,6:0.7,7:0.7,8:0.7,12:1.3,13:1.3,14:1.3,15:1.3,16:1.3,18:0.4}
import glob, wave as _w
def _load(p):
    w=_w.open(p); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768; return x
REAL=[_load(p) for p in sorted(glob.glob('/Users/mattbamber/Work/comedia-br/assets/sfx_real/clap_*.wav'))]
def rclap(): return REAL[rng.integers(len(REAL))]
# exact shot starts from rendered frame counts
F=[round((T[i+1]-T[i])*30) for i in range(len(T)-1)]
T=[0]+list(np.cumsum(F)/30.0)
tl=Timeline(29.2); tl.room(-48)
tl.bed(0,12.8,crowd_murmur(12.8,6),-40)                  # meeting room, very quiet (awkward)
for i,r in RATE.items():
    a,b=T[i-1],T[i]; k=0
    while True:
        t=a+k/r                                            # clap() hits when (rate*t)%1==0
        if t>=b-0.05: break
        tl.add(t,rclap(),-6 if r<1 else -9); k+=1
tl.add(2.4,hand_rub(1.9),-20)                              # turns it into rubbing
for c in (9.0,14.0,20.3): tl.add(c-0.35,whoosh(0.5),-18)   # Primeiro / Segundo / Terceiro
tl.bed(14.0,17.7,cricket_night(3.7),-32); tl.steps(14.0,17.7,0.5,-20)
tl.add(17.7,car_engine(1.0),-20)
tl.bed(18.7,19.6,chew(0.9),-22)
tl.bed(19.6,26.2,snore(6.6),-26)
tl.add(23.4,glow_hum(2.6),-20)
tl.add(T[17]+2.5,rclap(),0)                      # THE clap at his ear: loud
tl.add(26.0,whoosh(0.3,up=False),-26)                      # 'Espere' – silence
for k in range(30): tl.add(T[19]+rng.uniform(0,1.15),rclap(),-14)          # crowd claps back
tl.write("sfx.wav",reverb=0.08); print("ok")
