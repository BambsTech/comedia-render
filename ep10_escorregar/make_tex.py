# EP10 textures: mall shop signs, the yellow wet-floor sign, shop window fronts.
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

def sign(name, txt, bg, fg, w=1200, h=240):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im)
    s = 150
    while True:
        f = ImageFont.truetype(F, s); b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] < w * 0.86 or s < 30: break
        s -= 6
    d.text(((w - (b[2] - b[0])) / 2 - b[0], (h - (b[3] - b[1])) / 2 - b[1]), txt, font=f, fill=fg)
    im.save(f"{D}/{name}.png")

shops = [("CALÇADOS", (200, 30, 60), (255, 255, 255)), ("PÃO DE QUEIJO", (250, 190, 30), (90, 40, 10)),
         ("FARMÁCIA", (20, 140, 80), (255, 255, 255)), ("LOJA DE 1,99", (30, 70, 190), (255, 230, 40)),
         ("AÇAÍ", (110, 30, 120), (255, 255, 255)), ("ÓTICA", (20, 20, 25), (255, 255, 255))]
for i, (t, bg, fg) in enumerate(shops): sign(f"loja{i}", t, bg, fg)

# Wet-floor A-frame face: yellow, black warning triangle with a slipping figure, CUIDADO / PISO MOLHADO
w, h = 600, 1000
im = Image.new("RGB", (w, h), (255, 205, 0)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, w - 1, h - 1), outline=(20, 20, 20), width=14)
f1 = ImageFont.truetype(F, 112); f2 = ImageFont.truetype(F, 92)
def ctext(y, t, f):
    b = d.textbbox((0, 0), t, font=f); d.text(((w - (b[2] - b[0])) / 2 - b[0], y), t, font=f, fill=(15, 15, 15))
ctext(60, "CUIDADO", f1)
d.polygon([(300, 250), (520, 640), (80, 640)], fill=(15, 15, 15)); d.polygon([(300, 310), (465, 605), (135, 605)], fill=(255, 205, 0))
# slipping stick figure
k = (15, 15, 15)
d.ellipse((318, 380, 358, 420), fill=k)
d.line([(330, 425), (290, 500)], fill=k, width=18); d.line([(290, 500), (250, 470)], fill=k, width=16); d.line([(290, 500), (350, 560)], fill=k, width=16)
d.line([(330, 440), (380, 420)], fill=k, width=14); d.line([(320, 445), (270, 430)], fill=k, width=14)
d.line([(200, 585), (420, 585)], fill=k, width=8)
ctext(700, "PISO", f2); ctext(820, "MOLHADO", f2)
im.save(f"{D}/piso_molhado.png")
print("ok")
