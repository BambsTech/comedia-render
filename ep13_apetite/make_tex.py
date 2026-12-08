# EP13 textures: chalkboard menu, wall clock at 12:00, checker floor.
from PIL import Image, ImageDraw, ImageFont
import os, math
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
w, h = 1000, 1300
im = Image.new("RGB", (w, h), (28, 40, 34)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, w - 1, h - 1), outline=(120, 80, 40), width=40)
f1 = ImageFont.truetype(F, 110); f2 = ImageFont.truetype(FB, 70)
d.text((w / 2, 120), "CARDÁPIO", font=f1, fill=(250, 240, 200), anchor="mm")
y = 300
for a, b in (("PRATO FEITO", "R$ 25"), ("FEIJOADA (SÁB)", "R$ 39"), ("FRANGO C/ FAROFA", "R$ 28"), ("PUDIM", "R$ 9"), ("CAFEZINHO", "R$ 4")):
    d.text((90, y), a, font=f2, fill=(240, 240, 230)); d.text((w - 90, y), b, font=f2, fill=(255, 210, 80), anchor="ra"); y += 170
im.save(f"{D}/menu.png")
s = 600
im = Image.new("RGB", (s, s), (240, 240, 235)); d = ImageDraw.Draw(im)
d.ellipse((10, 10, s - 10, s - 10), fill=(250, 250, 245), outline=(30, 30, 30), width=26)
for k in range(12):
    a = math.radians(k * 30); r1, r2 = 230, 260 if k % 3 else 200
    d.line((s / 2 + r1 * math.sin(a), s / 2 - r1 * math.cos(a), s / 2 + r2 * math.sin(a), s / 2 - r2 * math.cos(a)), fill=(30, 30, 30), width=14)
d.line((s / 2, s / 2, s / 2, s / 2 - 210), fill=(20, 20, 20), width=18); d.line((s / 2, s / 2, s / 2 + 4, s / 2 - 150), fill=(20, 20, 20), width=26)
d.ellipse((s / 2 - 18, s / 2 - 18, s / 2 + 18, s / 2 + 18), fill=(200, 30, 30))
im.save(f"{D}/clock.png")
n, c = 8, 128
im = Image.new("RGB", (n * c, n * c)); d = ImageDraw.Draw(im)
for i in range(n):
    for j in range(n):
        d.rectangle((i * c, j * c, i * c + c, j * c + c), fill=(235, 232, 222) if (i + j) % 2 else (40, 40, 44))
im.save(f"{D}/piso.png"); print("ok")
