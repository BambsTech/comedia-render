from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
def ct(d, w, y, t, s, fill):
    f = ImageFont.truetype(F, s); b = d.textbbox((0, 0), t, font=f); d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)
im = Image.new("RGB", (1600, 360), (20, 30, 60)); d = ImageDraw.Draw(im); ct(d, 1600, 70, "BARBEARIA DO JEFF", 150, (250, 200, 40)); im.save(f"{D}/sign.png")
im = Image.new("RGB", (900, 1200), (250, 245, 230)); d = ImageDraw.Draw(im)
ct(d, 900, 60, "CORTE", 150, (220, 30, 40)); ct(d, 900, 250, "DO VALDIR", 110, (20, 30, 60))
d.ellipse((230, 450, 670, 950), fill=(90, 55, 30)); d.polygon([(380, 560), (520, 610), (470, 780), (360, 720)], fill=(235, 190, 160))
ct(d, 900, 1010, "R$ 80", 120, (220, 30, 40)); im.save(f"{D}/poster.png")
im = Image.new("RGB", (600, 600), (255, 255, 255)); d = ImageDraw.Draw(im)
d.ellipse((10, 10, 590, 590), outline=(30, 30, 30), width=24)
d.line((300, 300, 300, 110), fill=(30, 30, 30), width=20); d.line((300, 300, 430, 360), fill=(30, 30, 30), width=20); im.save(f"{D}/clock.png")
print("ok")
