# EP17 textures: slide chart, company signs, VENDIDO contract, crayon drawings, Dia dos Pais banner.
from PIL import Image, ImageDraw, ImageFont
import os, random
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
def ct(d, w, y, t, font, s, fill):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)
# slide: Q3 bar chart
im = Image.new("RGB", (1600, 900), (255, 255, 255)); d = ImageDraw.Draw(im)
ct(d, 1600, 50, "RESULTADOS Q3", F, 90, (20, 40, 90))
for i, (h, c) in enumerate(((300, (40, 120, 220)), (420, (40, 170, 90)), (360, (250, 190, 30)), (560, (230, 40, 60)))):
    d.rectangle((260 + i * 300, 820 - h, 440 + i * 300, 820), fill=c)
d.line((200, 822, 1420, 822), fill=(30, 30, 30), width=8); im.save(f"{D}/slide.png")
# old company sign + new sign
for name, txt, bg, fg in (("sign_old", "SILVA & CIA", (20, 40, 90), (255, 255, 255)), ("sign_new", "PAI & FILHO", (255, 45, 122), (255, 255, 255))):
    im = Image.new("RGB", (2000, 400), bg); d = ImageDraw.Draw(im); ct(d, 2000, 80, txt, F, 230, fg); im.save(f"{D}/{name}.png")
# wall logo (office)
im = Image.new("RGB", (1400, 300), (255, 255, 255)); d = ImageDraw.Draw(im); ct(d, 1400, 50, "PAI & FILHO LTDA", F, 140, (255, 45, 122)); im.save(f"{D}/logo_wall.png")
# contract with VENDIDO stamp
im = Image.new("RGB", (900, 1200), (250, 248, 240)); d = ImageDraw.Draw(im)
ct(d, 900, 60, "CONTRATO DE COMPRA", F, 60, (30, 30, 30))
for y in range(220, 1000, 50): d.line((90, y, 810 - (y % 150), y), fill=(150, 150, 150), width=8)
s = Image.new("RGBA", (800, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
sd.rounded_rectangle((8, 8, 792, 252), 30, outline=(220, 20, 40), width=22); ct(sd, 800, 45, "VENDIDO", F, 150, (220, 20, 40))
s = s.rotate(18, expand=True); im.paste(s, (30, 380), s); im.save(f"{D}/contract.png")
# crayon drawings (kid style): stick figures "PAI" + heart, house, sun
R = random.Random(3)
def wobble(d, pts, c, w=12):
    q = [(x + R.uniform(-6, 6), y + R.uniform(-6, 6)) for x, y in pts]; d.line(q, fill=c, width=w, joint="curve")
for k in range(4):
    im = Image.new("RGB", (600, 800), (255, 255, 255)); d = ImageDraw.Draw(im)
    bg = [(255, 240, 120), (180, 230, 255), (255, 200, 220), (200, 255, 200)][k]; d.rectangle((0, 0, 600, 800), fill=bg)
    d.ellipse((440, 30, 560, 150), fill=(255, 200, 0))
    for cx, h, c in ((200, 300, (20, 60, 200)), (400, 220, (220, 30, 40))):
        d.ellipse((cx - 45, 680 - h - 90, cx + 45, 680 - h), outline=c, width=12)
        wobble(d, [(cx, 680 - h), (cx, 680 - h * 0.35)], c); wobble(d, [(cx - 70, 680 - h * 0.75), (cx + 70, 680 - h * 0.75)], c)
        wobble(d, [(cx - 50, 700), (cx, 680 - h * 0.35), (cx + 50, 700)], c)
    wobble(d, [(245, 450), (355, 460)], (30, 30, 30), 10)
    ct(d, 600, 40, ["PAI", "EU + PAI", "MEU PAI", "PAI ♥"][k] if k != 3 else "PAI", F, 80, (220, 30, 40))
    im.save(f"{D}/draw{k}.png")
# Dia dos Pais banner
im = Image.new("RGB", (2400, 420), (255, 255, 255)); d = ImageDraw.Draw(im)
cols = [(230, 40, 60), (40, 120, 220), (250, 190, 30), (40, 170, 90)]
for k in range(24): d.polygon([(k * 100, 0), (k * 100 + 100, 0), (k * 100 + 50, 80)], fill=cols[k % 4])
ct(d, 2400, 130, "FELIZ DIA DOS PAIS!", F, 200, (255, 45, 122)); im.save(f"{D}/banner.png")
print("tex ok")
