# EP20 textures: bank-app PIX screens, notification cards, card machine screen, Paulista LED screen. Generic bank, no real brand.
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Arial.ttf"
TEAL = (0, 160, 150); PURP = (110, 40, 200); RED = (225, 35, 50)


def ct(d, w, y, t, font, s, fill, x0=0):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text((x0 + (w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)


def txt(d, x, y, t, font, s, fill):
    d.text((x, y), t, font=ImageFont.truetype(font, s), fill=fill)


def check(d, cx, cy, r, fill):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill)
    d.line((cx - r * 0.45, cy, cx - r * 0.1, cy + r * 0.38, cx + r * 0.5, cy - r * 0.35), fill=(255, 255, 255), width=int(r * 0.2))


# 1. phone: PIX sent to the WRONG person
im = Image.new("RGB", (1080, 2200), (255, 255, 255)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 260), fill=PURP); txt(d, 60, 110, "Meu Banco", FB, 64, (255, 255, 255))
check(d, 540, 520, 150, TEAL)
ct(d, 1080, 740, "PIX enviado", F, 90, (30, 30, 30))
ct(d, 1080, 900, "R$ 500,00", F, 150, (30, 30, 30))
ct(d, 1080, 1120, "para", FR, 56, (120, 120, 120))
d.rounded_rectangle((80, 1210, 1000, 1420), 40, fill=(255, 228, 230))
ct(d, 920, 1245, "MARIA S.", F, 110, RED, x0=80)
ct(d, 1080, 1480, "Chave: (21) 9••••-4417", FR, 50, (120, 120, 120))
ct(d, 1080, 1560, "Hoje, 14:32", FR, 50, (120, 120, 120))
d.rounded_rectangle((80, 1900, 1000, 2060), 80, fill=PURP); ct(d, 920, 1945, "Concluir", FB, 64, (255, 255, 255), x0=80)
im.save(f"{D}/pix_wrong.png")


def panel(name, w, h, draw, outline=(20, 20, 20)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w - 6, h - 6), 50, fill=(255, 255, 255, 255), outline=outline + (255,), width=8)
    draw(d, w, h); im.save(f"{D}/{name}.png")


def notif(d, x, y, w, title, body, col=PURP):
    d.rounded_rectangle((x, y, x + w, y + 210), 40, fill=(245, 245, 248))
    d.rounded_rectangle((x + 30, y + 40, x + 160, y + 170), 30, fill=col); ct(d, 130, y + 62, "$", F, 90, (255, 255, 255), x0=x + 30)
    txt(d, x + 200, y + 35, title, FB, 58, (30, 30, 30)); txt(d, x + 200, y + 115, body, FR, 54, (80, 80, 80))


# 2. floating card: PIX ENVIADO → MARIA S. (frame 0)
panel("ui_pixsent", 1500, 330, lambda d, w, h: (check(d, 150, h / 2, 95, TEAL), txt(d, 290, 60, "PIX ENVIADO  R$ 500", F, 88, (30, 30, 30)),
                                                txt(d, 290, 185, "para MARIA S.  ✗".replace("✗", ""), F, 80, RED)))
# 3. typed message asking her to return it
panel("ui_msg", 1400, 300, lambda d, w, h: (d.rounded_rectangle((40, 40, w - 40, h - 40), 40, fill=(217, 253, 211)),
                                            txt(d, 90, 95, "Oi! Pode devolver, por favor?", FB, 76, (30, 30, 30))))
# 4. her reply (read, no answer) → "visualizado"
panel("ui_seen", 1100, 260, lambda d, w, h: (txt(d, 70, 80, "Visualizado 14:33", FB, 80, (90, 90, 90))))
# 5. stack of 1-cent PIX with "devolve"
def stack(d, w, h, n=4):
    for k in range(n):
        notif(d, 30, 30 + k * 240, w - 60, "PIX recebido  R$ 0,01", "Valdir: devolve", TEAL)
panel("ui_cents", 1300, 1020, lambda d, w, h: stack(d, w, h))
# 6. the twist: she sends HIM PIX every day
def stack2(d, w, h):
    for k, v in enumerate(("R$ 20,00", "R$ 50,00", "R$ 100,00", "R$ 500,00")):
        notif(d, 30, 30 + k * 240, w - 60, f"PIX recebido  {v}", "Maria S.: toma, sai daqui", PURP)
panel("ui_paid", 1300, 1020, stack2)
# 7. phone: 1-cent PIX screen
im = Image.new("RGB", (1080, 2200), (255, 255, 255)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1080, 260), fill=PURP); txt(d, 60, 110, "Meu Banco", FB, 64, (255, 255, 255))
ct(d, 1080, 380, "Transferir via PIX", FB, 70, (30, 30, 30))
ct(d, 1080, 560, "R$ 0,01", F, 200, (30, 30, 30))
ct(d, 1080, 860, "para MARIA S.", FB, 70, (120, 120, 120))
txt(d, 90, 1060, "Descrição", FB, 52, (120, 120, 120))
d.rounded_rectangle((80, 1140, 1000, 1330), 30, outline=PURP, width=8); txt(d, 130, 1185, "devolve", F, 90, RED)
txt(d, 90, 1420, "Repetir todo dia", FB, 56, (30, 30, 30)); d.rounded_rectangle((820, 1410, 980, 1490), 40, fill=TEAL); d.ellipse((905, 1415, 975, 1485), fill=(255, 255, 255))
d.rounded_rectangle((80, 1900, 1000, 2060), 80, fill=PURP); ct(d, 920, 1945, "Enviar", FB, 64, (255, 255, 255), x0=80)
im.save(f"{D}/pix_cent.png")
# 8. card machine screen
im = Image.new("RGB", (600, 420), (225, 240, 220)); d = ImageDraw.Draw(im)
ct(d, 600, 50, "VALOR", FB, 60, (40, 60, 40)); ct(d, 600, 160, "R$ 500,00", F, 92, (20, 30, 20)); ct(d, 600, 320, "APROXIME", FB, 54, (40, 60, 40))
im.save(f"{D}/maq.png")
# 9. Paulista LED screen
im = Image.new("RGB", (2400, 1350), (10, 12, 18)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 2400, 230), fill=(250, 200, 20)); ct(d, 2400, 50, "DEVOLVE, MARIA", F, 140, (10, 12, 18))
d.rounded_rectangle((120, 330, 1500, 1230), 60, fill=(255, 255, 255))
txt(d, 200, 400, "CHAVE PIX", F, 110, PURP); txt(d, 200, 590, "(21) 9••••-4417", F, 104, (20, 20, 20))
txt(d, 200, 800, "MARIA S.", F, 150, RED); txt(d, 200, 1020, "manda um oi pra ela", FB, 70, (90, 90, 90))
import random
R = random.Random(2); x0, y0, c = 1620, 380, 26
d.rectangle((x0 - 30, y0 - 30, x0 + 25 * c + 30, y0 + 25 * c + 30), fill=(255, 255, 255))
for i in range(25):
    for j in range(25):
        if (i < 7 and j < 7) or (i < 7 and j > 17) or (i > 17 and j < 7):
            on = i in (0, 6) or j in (0, 6) or j in (18, 24) or i in (18, 24) or (2 <= i % 18 <= 4 and 2 <= j % 18 <= 4)
        else: on = R.random() < 0.5
        if on: d.rectangle((x0 + j * c, y0 + i * c, x0 + j * c + c - 1, y0 + i * c + c - 1), fill=(0, 0, 0))
im.save(f"{D}/paulista.png")
print("ok")
