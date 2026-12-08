# EP21 textures: hook card, waiting-room wall sign, toy shop sign, store price screen, framed picture, rush seat.
from PIL import Image, ImageDraw, ImageFont
import os, random
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
os.makedirs(D, exist_ok=True)
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def ct(d, w, y, t, font, s, fill, x0=0):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text((x0 + (w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)


# 1. hook card (overlay PNG, 1080 wide): black band, white headline, small yellow line
im = Image.new("RGBA", (1080, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rounded_rectangle((40, 20, 1040, 310), 28, fill=(10, 10, 10, 235))
ct(d, 1080, 60, "FOI A CADEIRA.", F, 104, (255, 255, 255))
ct(d, 1080, 212, "ninguém acredita em você", FB, 54, (255, 215, 30))
im.save(f"{D}/hook.png")

# 2. wall sign (white plaque, black text)
im = Image.new("RGB", (1200, 560), (250, 250, 246)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1199, 559), outline=(30, 30, 30), width=16)
ct(d, 1200, 80, "SILÊNCIO,", F, 150, (25, 25, 25))
ct(d, 1200, 250, "POR FAVOR.", F, 150, (25, 25, 25))
ct(d, 1200, 440, "A GENTE SABE QUE FOI VOCÊ.", FB, 62, (190, 30, 30))
im.save(f"{D}/sign.png")

# 3. toy shop sign
im = Image.new("RGB", (2000, 420), (230, 40, 45)); d = ImageDraw.Draw(im)
cols = [(255, 215, 30), (255, 255, 255), (60, 170, 255), (120, 230, 90), (255, 140, 200)]
f = ImageFont.truetype(F, 250); tw = sum(d.textbbox((0, 0), c, font=f)[2] - d.textbbox((0, 0), c, font=f)[0] + 18 for c in "BRINQUEDOS")
if tw > 1880: f = ImageFont.truetype(F, int(250 * 1880 / tw))
x = 60
for k, ch in enumerate("BRINQUEDOS"):
    b = d.textbbox((0, 0), ch, font=f); d.text((x - b[0], 70 - b[1]), ch, font=f, fill=cols[k % 5]); x += b[2] - b[0] + 18
im.save(f"{D}/toys.png")

# 4. toy shelves (backdrop behind shop window)
R = random.Random(7)
im = Image.new("RGB", (1600, 1000), (245, 235, 215)); d = ImageDraw.Draw(im)
for row in range(4):
    y = 60 + row * 240
    d.rectangle((0, y + 200, 1600, y + 220), fill=(150, 100, 60))
    x = 20
    while x < 1560:
        w = R.randint(60, 150); h = R.randint(80, 190); c = R.choice(cols + [(230, 40, 45), (150, 90, 220)])
        if R.random() < 0.4: d.ellipse((x, y + 200 - h, x + w, y + 200), fill=c)
        else: d.rounded_rectangle((x, y + 200 - h, x + w, y + 200), 14, fill=c)
        x += w + R.randint(10, 30)
im.save(f"{D}/shelves.png")

# 5. convenience store price screen
im = Image.new("RGB", (1400, 620), (15, 20, 40)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1400, 130), fill=(230, 40, 45)); ct(d, 1400, 25, "OFERTAS DO DIA", F, 80, (255, 255, 255))
for k, (n, p) in enumerate((("Café", "R$ 4,99"), ("Pão de queijo", "R$ 3,50"), ("Refri 2L", "R$ 9,90"))):
    y = 180 + k * 140
    d.text((70, y), n, font=ImageFont.truetype(FB, 72), fill=(255, 255, 255))
    f2 = ImageFont.truetype(F, 80); b = d.textbbox((0, 0), p, font=f2); d.text((1330 - b[2], y - 4), p, font=f2, fill=(255, 215, 30))
im.save(f"{D}/prices.png")

# 6. framed picture (landscape painting)
im = Image.new("RGB", (900, 640), (120, 180, 230)); d = ImageDraw.Draw(im)
d.rectangle((0, 380, 900, 640), fill=(90, 160, 80)); d.ellipse((620, 70, 760, 210), fill=(255, 220, 90))
d.polygon([(0, 420), (260, 200), (520, 420)], fill=(110, 120, 140)); d.polygon([(300, 420), (560, 170), (860, 420)], fill=(90, 100, 125))
d.rectangle((0, 0, 899, 639), outline=(120, 80, 40), width=40)
im.save(f"{D}/picture.png")

# 7. woven rush seat (red)
im = Image.new("RGB", (512, 512), (200, 30, 35)); d = ImageDraw.Draw(im)
for i in range(0, 512, 32):
    d.line((i, 0, i, 512), fill=(160, 20, 25), width=4); d.line((0, i, 512, i), fill=(225, 55, 55), width=3)
im.save(f"{D}/rush.png")
print("ok")

# 8. brick shopfronts (day/night), 1000x1400
def brick(d, x0, y0, x1, y1, base, mortar):
    d.rectangle((x0, y0, x1, y1), fill=base)
    for r, y in enumerate(range(y0, y1, 40)):
        d.line((x0, y, x1, y), fill=mortar, width=5)
        off = 0 if r % 2 else 60
        for x in range(x0 + off, x1, 120): d.line((x, y, x, y + 40), fill=mortar, width=5)
AWN = [(200, 30, 40), (30, 120, 80), (40, 70, 160), (220, 130, 20)]
BR = [(150, 70, 50), (170, 95, 60), (130, 60, 55), (160, 110, 80)]
for night in (0, 1):
    for i in range(4):
        im = Image.new("RGB", (1000, 1400)); d = ImageDraw.Draw(im)
        brick(d, 0, 0, 1000, 1400, BR[i], (205, 190, 170) if not night else (90, 80, 90))
        for wx in (120, 580):
            lit = night and (i + wx) % 3 != 0
            d.rectangle((wx, 140, wx + 300, 520), fill=(255, 210, 120) if lit else ((120, 150, 180) if not night else (30, 35, 60)))
            d.rectangle((wx, 140, wx + 300, 520), outline=(240, 235, 225), width=14); d.line((wx + 150, 140, wx + 150, 520), fill=(240, 235, 225), width=10)
        d.rectangle((0, 760, 1000, 860), fill=AWN[i])
        for k in range(0, 1000, 100): d.rectangle((k, 760, k + 50, 860), fill=(250, 245, 235))
        d.rectangle((60, 880, 940, 1400), fill=(255, 215, 140) if night else (70, 90, 110))
        R2 = random.Random(i)
        for k in range(10):
            x = R2.randint(100, 860); h = R2.randint(60, 200)
            d.rectangle((x, 1400 - 80 - h, x + 60, 1400 - 80), fill=R2.choice(cols))
        d.rectangle((60, 880, 940, 1400), outline=(40, 40, 45), width=20)
        im.save(f"{D}/shop{'n' if night else 'd'}{i}.png")

# 9. distant city at night
R3 = random.Random(3)
im = Image.new("RGBA", (3000, 900), (14, 20, 66, 255)); d = ImageDraw.Draw(im)
x = 0
while x < 3000:
    w = R3.randint(140, 320); h = R3.randint(300, 880)
    d.rectangle((x, 900 - h, x + w, 900), fill=(25, 30, 70, 255))
    for yy in range(900 - h + 20, 900, 36):
        for xx in range(x + 14, x + w - 20, 30):
            if R3.random() < 0.45: d.rectangle((xx, yy, xx + 16, yy + 20), fill=(255, 215, 120, 255))
    x += w + R3.randint(0, 30)
im.save(f"{D}/citynight.png")

# 10. grey floor tiles
im = Image.new("RGB", (1024, 1024), (170, 172, 178)); d = ImageDraw.Draw(im)
for k in range(0, 1024, 128): d.line((k, 0, k, 1024), fill=(130, 132, 138), width=5); d.line((0, k, 1024, k), fill=(130, 132, 138), width=5)
im.save(f"{D}/tiles.png")
print("ok2")
