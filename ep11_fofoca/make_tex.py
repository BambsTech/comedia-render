# EP11 textures: office poster, cork board with notes, puppet-stage sign.
from PIL import Image, ImageDraw, ImageFont
import os, random
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def fit(d, txt, font, maxw, s):
    while True:
        f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] <= maxw or s < 20: return f, b
        s -= 4


def ctext(d, w, y, txt, font, s, fill):
    f, b = fit(d, txt, font, w * 0.86, s)
    d.text(((w - (b[2] - b[0])) / 2 - b[0], y), txt, font=f, fill=fill)
    return y + (b[3] - b[1])


# Poster: navy, sunrise strip, AQUI NINGUÉM / FALA DE / NINGUÉM
w, h = 800, 1100
im = Image.new("RGB", (w, h), (18, 30, 58)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, w, 330), fill=(245, 170, 60)); d.ellipse((w / 2 - 120, 190, w / 2 + 120, 430), fill=(255, 225, 120))
d.rectangle((0, 330, w, 360), fill=(18, 30, 58))
for i, x in enumerate(range(40, w, 90)):
    d.rectangle((x, 250 - (i % 3) * 25, x + 50, 330), fill=(30, 40, 70))
y = 430
for t in ("AQUI NINGUÉM", "FALA DE", "NINGUÉM"):
    y = ctext(d, w, y, t, F, 120, (255, 255, 255)) + 40
ctext(d, w, y + 40, "— A Diretoria", FB, 54, (245, 170, 60))
d.rectangle((0, 0, w - 1, h - 1), outline=(10, 10, 10), width=12)
im.save(f"{D}/poster.png")

# Cork board with pinned notes
w, h = 1400, 900
R = random.Random(3)
im = Image.new("RGB", (w, h), (176, 130, 80)); d = ImageDraw.Draw(im)
for _ in range(9000):
    x, y = R.randrange(w), R.randrange(h); c = R.randint(120, 200)
    d.point((x, y), fill=(c, int(c * 0.74), int(c * 0.45)))
notes = [(255, 250, 235), (255, 240, 120), (255, 200, 210), (190, 230, 255), (255, 255, 255)]
for k in range(9):
    nw, nh = R.randint(200, 300), R.randint(220, 320)
    x = 60 + (k % 5) * 265 + R.randint(-20, 20); y = 60 + (k // 5) * 420 + R.randint(-20, 40)
    d.rectangle((x, y, x + nw, y + nh), fill=notes[k % 5], outline=(120, 100, 80), width=2)
    for ln in range(5):
        ly = y + 50 + ln * 40
        d.line((x + 24, ly, x + nw - R.randint(30, 90), ly), fill=(90, 90, 110), width=6)
    d.ellipse((x + nw / 2 - 12, y + 8, x + nw / 2 + 12, y + 32), fill=(220, 40, 40))
d.rectangle((0, 0, w - 1, h - 1), outline=(120, 80, 40), width=30)
im.save(f"{D}/cork.png")

# Stage sign
w, h = 1200, 260
im = Image.new("RGB", (w, h), (200, 30, 40)); d = ImageDraw.Draw(im)
d.rectangle((10, 10, w - 10, h - 10), outline=(255, 205, 40), width=14)
ctext(d, w, 55, "TEATRINHO DA FOFOCA", F, 120, (255, 220, 60))
im.save(f"{D}/stage_sign.png")
print("ok")
