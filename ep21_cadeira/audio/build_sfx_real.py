import sys
sys.path.insert(0, "/Users/mattbamber/Work/comedia-br/tools")
from sfx import *
END = 27.1


def creak(d=0.35, rate=55, lo=350, hi=2200, seed=0):
    """Wooden chair creak: stick-slip impulse train with a wobbling rate, through wood resonances."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = 0.0
    while t < d:
        i = int(t * SR); x[i:i + 30] += r.uniform(0.5, 1.0) * np.exp(-np.arange(min(30, n - i)) / 6)
        t += 1 / (rate * (1 + 0.35 * np.sin(2 * np.pi * 3 * t) + r.uniform(-0.15, 0.15)))
    y = bandpass(x, lo, hi) + 0.5 * bandpass(x, 900, 1100)
    env = np.sin(np.pi * np.arange(n) / n) ** 0.6
    return norm(y * env)


def fart_squeak(d=0.8, seed=1):
    """The 'it sounds like a fart' squeak: low rubbery stick-slip, pitch sagging."""
    r = np.random.default_rng(seed); n = int(d * SR); x = np.zeros(n); t = 0.0
    while t < d:
        i = int(t * SR); x[i:i + 60] += np.exp(-np.arange(min(60, n - i)) / 18)
        t += 1 / (95 - 35 * t / d + r.uniform(-4, 4))
    y = bandpass(x, 60, 900) + 0.3 * bandpass(x, 900, 1600)
    env = np.minimum(1, np.arange(n) / (0.03 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.12 * SR))
    return norm(y * env)


tl = Timeline(END)
tl.room(-50)
# v01: the first squeak
tl.add(0.5, fart_squeak(0.95), -8)
# v03: rocking the chair to prove it (creak on each tilt)
t = 4.45; k = 0
while t < 6.85:
    tl.add(t, creak(0.26, 60 + 10 * (k % 3), seed=k), -14); t += 0.3125; k += 1
tl.add(5.4, fart_squeak(0.5, 2), -16)
tl.add(7.0, real("drum_tap", fade=0.01), -18)            # Erro.
for k, t in enumerate((8.4, 8.8, 9.2)): tl.add(t, whoosh(0.25), -30)
tl.add(9.9, pop(), -22)                                   # two fingers
tl.add(13.96, fart_squeak(0.7, 3), -9)                    # range de novo
tl.add(14.9, creak(0.9, 45, seed=9), -14)                 # mais alto
# street at sunset
tl.bed(16.4, 18.4, real("street", 3.0, 2.2), -28)
tl.steps(16.4, 18.4, rate=0.5, gain_db=-24)
tl.add(17.2, creak(0.3, 50, seed=4), -20)
# store, toy shop: squeak every place he goes
tl.add(19.15, fart_squeak(0.42, 5), -10)
tl.add(19.85, fart_squeak(0.6, 6), -10)
tl.add(19.6, glow_hum(1.1), -30)
# night street
tl.bed(20.7, 27.1, real("crickets", 2.0, 6.5), -30)
tl.steps(20.7, 22.7, rate=0.5, gain_db=-24)
# bedroom: chair overhead creaks while swaying
for k, t in enumerate((22.9, 23.5, 24.1)): tl.add(t, creak(0.4, 50, seed=20 + k), -15)
tl.add(24.95, fart_squeak(0.7, 7), -10)
tl.add(25.45, whoosh(0.3), -26)                           # pillow down
tl.add(26.1, fart_squeak(0.5, 8), -12)
tl.write("sfx_real.wav", reverb=0.08); print("ok")
