# EP23 textures: shop sign, chalkboard menu, wall tiles, price tags.
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"; os.makedirs(D, exist_ok=True)
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
CH = "/System/Library/Fonts/Supplemental/Chalkduster.ttf"
def ct(d, w, y, t, font, s, fill):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)
im = Image.new("RGB", (2000, 420), (180, 40, 30)); d = ImageDraw.Draw(im)
d.rectangle((14, 14, 1985, 405), outline=(250, 220, 150), width=10)
ct(d, 2000, 70, "PADARIA", F, 190, (252, 236, 200)); ct(d, 2000, 300, "PÃO QUENTINHO TODA HORA", FB, 64, (250, 210, 120))
im.save(f"{D}/sign.png")
im = Image.new("RGB", (1200, 1500), (28, 36, 32)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1199, 1499), outline=(120, 80, 40), width=40)
ct(d, 1200, 90, "CARDÁPIO", CH, 110, (245, 245, 235))
rows = [("Pão francês", "R$ 0,90"), ("Pão de queijo", "R$ 4,50"), ("Pão de forma", "R$ 9,90"), ("Pão na chapa", "R$ 7,00"), ("Pingado", "R$ 5,00"), ("Coxinha", "R$ 8,00")]
for k, (a, b) in enumerate(rows):
    f = ImageFont.truetype(CH, 66); y = 330 + k * 180
    d.text((110, y), a, font=f, fill=(245, 240, 225)); w = d.textbbox((0, 0), b, font=f)[2]; d.text((1090 - w, y), b, font=f, fill=(250, 215, 90))
im.save(f"{D}/menu.png")
im = Image.new("RGB", (1024, 1024), (240, 236, 226)); d = ImageDraw.Draw(im)
for i in range(0, 1024, 128):
    d.line((i, 0, i, 1024), fill=(205, 200, 190), width=6); d.line((0, i, 1024, i), fill=(205, 200, 190), width=6)
im.save(f"{D}/tiles.png")
im = Image.new("RGB", (1024, 1024), (235, 235, 232)); d = ImageDraw.Draw(im)
for i in range(8):
    for j in range(8):
        if (i + j) % 2: d.rectangle((i * 128, j * 128, i * 128 + 127, j * 128 + 127), fill=(40, 40, 44))
im.save(f"{D}/floor.png")
print("ok")
