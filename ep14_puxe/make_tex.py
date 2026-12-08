# EP14 textures: PUXE sticker, padaria sign, price board, party banner, 6:00 clock.
from PIL import Image, ImageDraw, ImageFont
import os, math
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
def ct(d, w, y, t, font, s, fill):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)
# PUXE sticker
im = Image.new("RGB", (800, 360), (250, 250, 245)); d = ImageDraw.Draw(im)
d.rounded_rectangle((12, 12, 788, 348), 40, outline=(200, 20, 30), width=18); ct(d, 800, 70, "PUXE", F, 210, (200, 20, 30)); im.save(f"{D}/puxe.png")
# padaria sign
im = Image.new("RGB", (1600, 300), (120, 40, 20)); d = ImageDraw.Draw(im)
d.rectangle((14, 14, 1586, 286), outline=(245, 200, 90), width=12); ct(d, 1600, 60, "PADARIA PÃO QUENTE", F, 140, (250, 215, 110)); im.save(f"{D}/sign.png")
# price board
im = Image.new("RGB", (900, 700), (30, 40, 35)); d = ImageDraw.Draw(im)
ct(d, 900, 40, "HOJE", F, 90, (250, 240, 200))
for i, (a, p) in enumerate((("Pão francês", "0,90"), ("Pão na chapa", "6,00"), ("Média", "5,00"), ("Pão de queijo", "4,50"), ("Sonho", "7,00"))):
    f = ImageFont.truetype(FB, 54); y = 190 + i * 95
    d.text((60, y), a, font=f, fill=(240, 240, 230)); d.text((680, y), p, font=f, fill=(250, 210, 90))
im.save(f"{D}/precos.png")
# party banner
im = Image.new("RGB", (1800, 320), (250, 250, 250)); d = ImageDraw.Draw(im)
cols = [(230, 40, 60), (40, 120, 220), (250, 190, 30), (40, 170, 90)]
for k in range(18): d.polygon([(k * 100, 0), (k * 100 + 100, 0), (k * 100 + 50, 70)], fill=cols[k % 4])
ct(d, 1800, 110, "FESTA DA FIRMA", F, 150, (30, 30, 60)); im.save(f"{D}/banner.png")
# clock 6:00
im = Image.new("RGB", (600, 600), (255, 255, 255)); d = ImageDraw.Draw(im)
d.ellipse((10, 10, 590, 590), fill=(250, 250, 248), outline=(30, 30, 30), width=24)
for h in range(12):
    a = math.radians(h * 30); d.line((300 + 230 * math.sin(a), 300 - 230 * math.cos(a), 300 + 265 * math.sin(a), 300 - 265 * math.cos(a)), fill=(30, 30, 30), width=14)
d.line((300, 300, 300, 450), fill=(20, 20, 20), width=22); d.line((300, 300, 300, 90), fill=(20, 20, 20), width=14); im.save(f"{D}/clock6.png")
print("ok")
