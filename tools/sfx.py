"""Free, local sound-effects kit for the comedy reels (numpy only, no samples, no paid tools).

Usage in an episode script:
    from sfx import *
    tl = Timeline(30.8)
    tl.add(1.2, clap(), -10)          # time (s), sound, gain dB
    tl.steps(0.0, 2.2, rate=0.48)     # footsteps
    tl.room(-46)                       # quiet room tone under everything
    tl.write("sfx.wav", reverb=0.18)
"""
import numpy as np, wave

SR = 44100
rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(d * SR)) / SR


def bandpass(x, lo, hi):
    """FFT band-pass (cheap and clean)."""
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1
    return x / m * peak


# ---------------- sounds ----------------
def clap(bright=1.0):
    """Real-sounding hand clap: 3-4 micro-bursts (palms meeting) + short body, band 700-4500 Hz."""
    d = 0.18; t = _t(d); x = np.zeros_like(t)
    off = 0.0
    for k in range(rng.integers(3, 5)):
        n = rng.standard_normal(len(t)) * np.exp(-np.maximum(t - off, 0) * 220) * (t >= off)
        x += n * (0.6 + 0.4 * rng.random())
        off += rng.uniform(0.004, 0.009)
    body = rng.standard_normal(len(t)) * np.exp(-t * 38) * 0.35
    x = bandpass(x + body, 650, 4500 * bright)
    x += bandpass(rng.standard_normal(len(t)) * np.exp(-t * 300), 150, 500) * 0.4  # low "thock"
    return norm(x)


def slow_clap(n, gap):
    """Lonely slow clap: n claps, gap seconds apart, slightly uneven."""
    out = np.zeros(int((n * gap + 0.3) * SR))
    for i in range(n):
        s = int((i * gap + rng.uniform(-0.02, 0.02)) * SR); c = clap(rng.uniform(0.85, 1.05))
        out[max(s, 0):max(s, 0) + len(c)] += c * rng.uniform(0.85, 1.0)
    return out


def hand_rub(d=1.2):
    """Palms rubbing: band noise with a back-and-forth swish."""
    t = _t(d); env = (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 2.6 * t))) * np.minimum(t / 0.08, 1) * np.minimum((d - t) / 0.1, 1)
    return norm(bandpass(rng.standard_normal(len(t)), 1800, 7000) * env, 0.5)


def step(surface="hard"):
    """Footstep = heel thump + toe scuff. surface: hard (pavement/wood) or soft (carpet)."""
    t = _t(0.16)
    heel = np.sin(2 * np.pi * (85 - 200 * t) * t) * np.exp(-t * 55)
    grit = bandpass(rng.standard_normal(len(t)), 900 if surface == "hard" else 300, 6000 if surface == "hard" else 2000)
    heel_click = grit * np.exp(-t * 120)
    toe = np.zeros_like(t); o = int(rng.uniform(0.045, 0.065) * SR)
    toe[o:] = grit[:len(t) - o] * np.exp(-t[:len(t) - o] * 90) * 0.55
    return norm(heel * 0.9 + heel_click * (0.7 if surface == "hard" else 0.25) + toe)


def whoosh(d=0.5, up=True):
    """Air swish: noise through a sweeping band, swelling in and out."""
    t = _t(d); env = np.sin(np.pi * t / d) ** 2
    x = rng.standard_normal(len(t)); out = np.zeros_like(x)
    seg = 1024
    for i in range(0, len(x), seg):
        p = i / len(x); c = 400 + (3200 if up else -0) * p if up else 3600 - 3200 * p
        out[i:i + seg] = bandpass(x[i:i + seg], c * 0.6, c * 1.6)
    return norm(out * env, 0.8)


def pop():
    """Cartoon pop for a gag beat."""
    t = _t(0.08)
    return norm(np.sin(2 * np.pi * (500 + 2600 * t) * t) * np.exp(-t * 60), 0.7)


def crowd_murmur(d, density=8):
    """Low indistinct room chatter (many band-passed noise 'voices' with syllable rhythm)."""
    t = _t(d); out = np.zeros_like(t)
    for _ in range(density):
        f = rng.uniform(140, 260); rate = rng.uniform(3, 5.5)
        syl = np.clip(np.sin(2 * np.pi * rate * t + rng.uniform(0, 6)), 0, 1) ** 2
        v = bandpass(rng.standard_normal(len(t)), f * 2, f * 9) * syl
        out += v
    return norm(out, 0.4)


def gasp(d=1.0):
    """Group intake of breath."""
    t = _t(d); env = np.minimum(t / 0.12, 1) * np.exp(-np.maximum(t - 0.25, 0) * 4)
    return norm(bandpass(rng.standard_normal(len(t)), 600, 5000) * env, 0.6)


def cricket_night(d):
    """Quiet night ambience: soft crickets + distant hum."""
    t = _t(d); out = bandpass(rng.standard_normal(len(t)), 60, 200) * 0.25
    for _ in range(3):
        f = rng.uniform(4200, 5200); r = rng.uniform(1.5, 3)
        gate = (np.sin(2 * np.pi * r * t + rng.uniform(0, 6)) > 0.6) * (np.sin(2 * np.pi * 30 * t) > 0)
        out += np.sin(2 * np.pi * f * t) * gate * 0.15
    return norm(out, 0.3)


def glow_hum(d=1.5):
    """Eerie rising hum for the glowing-eyes beat."""
    t = _t(d); f = 110 + 60 * t / d
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)
    return norm(x * np.minimum(t / 0.3, 1) * np.minimum((d - t) / 0.2, 1), 0.5)


def chew(d=1.2):
    t = _t(d); env = np.clip(np.sin(2 * np.pi * 2.2 * t), 0, 1) ** 3
    return norm(bandpass(rng.standard_normal(len(t)), 300, 2500) * env, 0.4)


def car_engine(d=1.5):
    t = _t(d); f = 38 + 4 * np.sin(2 * np.pi * 0.7 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + bandpass(rng.standard_normal(len(t)), 40, 400)
    return norm(bandpass(x, 30, 600), 0.5)


def snore(d=2.0):
    t = _t(d); env = np.clip(np.sin(2 * np.pi * 0.6 * t), 0, 1) ** 2
    return norm(bandpass(rng.standard_normal(len(t)), 80, 600) * env, 0.5)


# ---------------- timeline ----------------
def db(g):
    return 10 ** (g / 20)


class Timeline:
    def __init__(self, length):
        self.L = length; self.out = np.zeros(int(length * SR))

    def add(self, t, x, gain_db=-12):
        i = int(t * SR)
        if i >= len(self.out): return
        x = x[:len(self.out) - i]; self.out[i:i + len(x)] += x * db(gain_db)

    def steps(self, a, b, rate=0.5, gain_db=-16, surface="hard"):
        t = a + 0.05; k = 0
        while t < b:
            self.add(t, step(surface), gain_db - (2 if k % 2 else 0)); t += rate + rng.uniform(-0.03, 0.03); k += 1

    def bed(self, a, b, x, gain_db):
        """Ambience between a and b with short fades."""
        n = int((b - a) * SR); x = x[:n]
        f = min(int(0.15 * SR), n // 2); x = x.copy(); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        self.add(a, x, gain_db)

    def room(self, gain_db=-48):
        self.out += bandpass(rng.standard_normal(len(self.out)), 80, 1200) * db(gain_db)

    def write(self, path, reverb=0.15):
        x = self.out
        if reverb:
            ir_t = _t(0.6); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 9); ir[0] = 1 / reverb
            x = np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)))[:len(x)] * reverb
        x = np.tanh(x * 1.2) / 1.2
        w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


# ---------------- real recordings (free Mixkit licence, assets/sfx_real/mixkit) ----------------
import subprocess as _sp
_MK = "/Users/mattbamber/Work/comedia-br/assets/sfx_real/mixkit"
def real(name, start=0.0, dur=None, fade=0.08):
    """Load a real recording as mono float at SR, optional slice + short fades."""
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", f"{_MK}/{name}.mp3", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]
    x = np.frombuffer(_sp.run(cmd, capture_output=True).stdout, np.int16).astype(float) / 32768
    f = min(int(fade * SR), len(x) // 2)
    if f: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    return x

def peak_time(name):
    x = real(name, fade=0); w = int(0.1 * SR); e = np.convolve(x ** 2, np.ones(w), "valid"); return e.argmax() / SR
