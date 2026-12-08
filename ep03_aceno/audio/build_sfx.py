import numpy as np, wave
SR=44100; L=30.8; out=np.zeros(int(SR*L)); rng=np.random.default_rng(3)
def add(t,x,g):
    i=int(t*SR); x=x[:len(out)-i]; out[i:i+len(x)]+=x*g
def lp(x,a):  # one-pole lowpass
    y=np.zeros_like(x); s=0
    for k in range(len(x)): s+=a*(x[k]-s); y[k]=s
    return y
def step():
    n=int(.09*SR); t=np.arange(n)/SR
    thump=np.sin(2*np.pi*(90-300*t)*t)*np.exp(-t*45)
    scuff=lp(rng.standard_normal(n),0.25)*np.exp(-t*60)
    return thump*0.8+scuff*0.6
def whoosh(d=0.45):
    n=int(d*SR); t=np.arange(n)/SR; env=np.sin(np.pi*t/d)**2
    x=rng.standard_normal(n); y=np.zeros(n); s=0
    for k in range(n):
        a=0.02+0.25*(k/n); s+=a*(x[k]-s); y[k]=s
    return y*env*3
def gasp(d=1.2):
    n=int(d*SR); t=np.arange(n)/SR
    env=np.minimum(t/0.15,1)*np.exp(-np.maximum(t-0.3,0)*3)
    return lp(rng.standard_normal(n),0.12)*env*2.5
def pop():
    n=int(.06*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*(600+2000*t)*t)*np.exp(-t*70)
for a,b,r in [(0,2.2,0.48),(8.0,10.2,0.5),(16.6,19.1,0.52)]:
    t=a+0.1; k=0
    while t<b: add(t,step(),0.35 if k%2 else 0.28); t+=r+rng.uniform(-.03,.03); k+=1
for c in [11.5,16.6,22.2]: add(c-0.3,whoosh(),0.25)   # Primeiro / Segundo / Terceiro
for c in [19.1,26.3,27.4]: add(c,pop(),0.12)
add(26.3,gasp(),0.18)    # church reacts when he stands
out=np.clip(out,-1,1); w=wave.open("sfx.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out*32767).astype(np.int16).tobytes()); w.close(); print("ok")
