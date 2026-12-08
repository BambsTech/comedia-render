# EP19 textures: chat-app UI cards (audio sent, delete menu, 2x playback, 7-min recording), legenda placard, telão screen, crowd.
from PIL import Image, ImageDraw, ImageFont
import os, random
D = os.path.dirname(os.path.abspath(__file__)) + "/tex"
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"; FB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Arial.ttf"
GREEN = (0, 168, 132); DARKG = (7, 94, 84); BUB = (217, 253, 211); BG = (239, 234, 226); BLUE = (52, 183, 241)


def ct(d, w, y, t, font, s, fill, x0=0):
    f = ImageFont.truetype(font, s); b = d.textbbox((0, 0), t, font=f)
    d.text((x0 + (w - (b[2] - b[0])) / 2 - b[0], y - b[1]), t, font=f, fill=fill)


def txt(d, x, y, t, font, s, fill):
    d.text((x, y), t, font=ImageFont.truetype(font, s), fill=fill)


def mic(d, cx, cy, s, fill):
    d.rounded_rectangle((cx - s * 0.28, cy - s * 0.6, cx + s * 0.28, cy + s * 0.15), s * 0.28, fill=fill)
    d.arc((cx - s * 0.45, cy - s * 0.35, cx + s * 0.45, cy + s * 0.4), 0, 180, fill=fill, width=max(3, int(s * 0.1)))
    d.line((cx, cy + s * 0.4, cx, cy + s * 0.6), fill=fill, width=max(3, int(s * 0.1)))


def wave(d, x0, x1, ymid, h, fill, seed=1, played=0.0, pfill=None, bar=10, gap=7):
    R = random.Random(seed); x = x0; k = 0
    n = int((x1 - x0) / (bar + gap))
    while x < x1 - bar:
        a = h * (0.25 + 0.75 * abs(R.gauss(0, 0.55))); a = min(a, h)
        c = pfill if (pfill and k < played * n) else fill
        d.rounded_rectangle((x, ymid - a / 2, x + bar, ymid + a / 2), bar // 2, fill=c); x += bar + gap; k += 1


def ticks(d, x, y, s, fill):
    for dx in (0, s * 0.45):
        d.line((x + dx, y + s * 0.5, x + dx + s * 0.3, y + s * 0.8, x + dx + s * 0.9, y), fill=fill, width=max(3, int(s * 0.16)))


def audio_bubble(d, x, y, w, h, dur, seed=1, played=0.0, avatar=(250, 190, 30), name=None):
    d.rounded_rectangle((x, y, x + w, y + h), 36, fill=BUB)
    d.ellipse((x + 24, y + h / 2 - 55, x + 134, y + h / 2 + 55), fill=avatar)
    ct(d, 110, y + h / 2 - 40, "V", F, 70, (255, 255, 255), x0=x + 24)
    px = x + 170; py = y + h / 2
    d.polygon([(px, py - 34), (px, py + 34), (px + 56, py)], fill=(84, 101, 111))
    wave(d, px + 90, x + w - 40, py - 12, 70, (150, 170, 175), seed, played, BLUE)
    txt(d, px + 90, y + h - 62, dur, FR, 40, (100, 110, 115))
    ticks(d, x + w - 120, y + h - 60, 48, BLUE)
    if name: txt(d, x + 30, y + 14, name, FB, 38, DARKG)


def header(d, w, title, sub):
    d.rectangle((0, 0, w, 220), fill=DARKG)
    d.ellipse((40, 55, 150, 165), fill=(255, 200, 220)); ct(d, 110, 75, "F", F, 64, (200, 40, 90), x0=40)
    txt(d, 180, 55, title, FB, 62, (255, 255, 255)); txt(d, 180, 135, sub, FR, 40, (200, 230, 225))


# 1. group chat: audio just sent (phone screen 1080x2200)
def chat(name, extra=None):
    im = Image.new("RGB", (1080, 2200), BG); d = ImageDraw.Draw(im)
    header(d, 1080, "Família 🙏".replace("🙏", "Unida"), "Tia Cida, Jefferson, Bruna, Seu Jorge...")
    d.rounded_rectangle((60, 330, 700, 470), 30, fill=(255, 255, 255)); txt(d, 90, 350, "Tia Cida", FB, 38, (200, 40, 90))
    txt(d, 90, 400, "Bom dia família 🌻".replace("🌻", ""), FR, 44, (30, 30, 30))
    d.rounded_rectangle((60, 520, 760, 660), 30, fill=(255, 255, 255)); txt(d, 90, 540, "Tia Cida", FB, 38, (200, 40, 90))
    txt(d, 90, 590, "Quem vai trazer a farofa?", FR, 44, (30, 30, 30))
    if extra: extra(im, d)
    d.rectangle((0, 2040, 1080, 2200), fill=(240, 240, 240)); d.rounded_rectangle((30, 2065, 880, 2175), 55, fill=(255, 255, 255))
    txt(d, 80, 2095, "Mensagem", FR, 46, (150, 150, 150)); d.ellipse((910, 2060, 1030, 2180), fill=GREEN); mic(d, 970, 2125, 70, (255, 255, 255))
    im.save(f"{D}/{name}.png")


chat("wa_sent", lambda im, d: audio_bubble(d, 220, 760, 820, 220, "0:41", 3))


def deleting(im, d):
    audio_bubble(d, 220, 760, 820, 220, "0:41", 3)
    d.rectangle((0, 0, 1080, 2200), fill=None)
    ov = Image.new("RGBA", im.size, (0, 0, 0, 110)); im.paste(ov, (0, 0), ov); d2 = ImageDraw.Draw(im)
    d2.rounded_rectangle((120, 1050, 960, 1560), 40, fill=(255, 255, 255))
    txt(d2, 180, 1100, "Apagar mensagem?", FB, 58, (30, 30, 30))
    d2.rounded_rectangle((170, 1220, 910, 1340), 30, fill=(255, 225, 225)); ct(d2, 740, 1252, "APAGAR PARA TODOS", F, 50, (220, 30, 40), x0=170)
    ct(d2, 740, 1400, "Apagar para mim", FB, 46, (0, 150, 120), x0=170); ct(d2, 740, 1475, "Cancelar", FB, 46, (0, 150, 120), x0=170)


chat("wa_delete", deleting)

# 2. floating UI cards (transparent rounded panels for 3D space)
def panel(name, w, h, draw):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, w - 6, h - 6), 50, fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=8)
    draw(d, w, h); im.save(f"{D}/{name}.png")


def rec(d, w, h, t, pulse=True):
    d.ellipse((50, h / 2 - 32, 114, h / 2 + 32), fill=(235, 40, 50)); txt(d, 140, h / 2 - 45, t, F, 80, (30, 30, 30))
    wave(d, 470, w - 200, h / 2, 110, (235, 40, 50), 9, bar=12, gap=8)
    d.ellipse((w - 170, h / 2 - 70, w - 30, h / 2 + 70), fill=GREEN); mic(d, w - 100, h / 2 + 4, 80, (255, 255, 255))


panel("ui_rec", 1500, 300, lambda d, w, h: rec(d, w, h, "0:41"))
panel("ui_rec2", 1500, 300, lambda d, w, h: rec(d, w, h, "0:03"))
panel("ui_rec7", 1500, 300, lambda d, w, h: rec(d, w, h, "7:00"))
panel("ui_delete", 1300, 300, lambda d, w, h: (d.rounded_rectangle((40, 40, w - 40, h - 40), 40, fill=(255, 225, 225)),
                                               ct(d, w, h / 2 - 50, "APAGAR PARA TODOS", F, 92, (220, 30, 40))))


def twox(d, w, h):
    audio_bubble(d, 30, 30, w - 330, h - 60, "0:41", 3, played=0.65)
    d.rounded_rectangle((w - 270, h / 2 - 85, w - 40, h / 2 + 85), 85, fill=(84, 101, 111)); ct(d, 230, h / 2 - 62, "2x", F, 110, (255, 255, 255), x0=w - 270)


panel("ui_2x", 1500, 300, twox)
panel("ui_bubble", 1100, 300, lambda d, w, h: audio_bubble(d, 30, 30, w - 60, h - 60, "3:12", 5))
panel("ui_bubble2", 1100, 300, lambda d, w, h: audio_bubble(d, 30, 30, w - 60, h - 60, "5:47", 8, avatar=(90, 160, 240)))
panel("ui_bubble3", 1100, 300, lambda d, w, h: audio_bubble(d, 30, 30, w - 60, h - 60, "1:05", 11, avatar=(240, 90, 140)))

# 3. phone screen: 7-minute recording
def long_rec(im, d):
    d.rectangle((0, 1700, 1080, 2040), fill=(255, 255, 255))
    d.ellipse((60, 1830, 120, 1890), fill=(235, 40, 50)); txt(d, 150, 1800, "7:00", F, 96, (30, 30, 30))
    wave(d, 60, 1020, 1970, 90, (235, 40, 50), 21, bar=10, gap=7)
    txt(d, 520, 1830, "< deslize para cancelar", FR, 40, (150, 150, 150))


chat("wa_long", long_rec)

# 4. legenda placard (white board, black subtitle band)
im = Image.new("RGB", (1400, 600), (255, 255, 255)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 1399, 599), outline=(30, 30, 30), width=14)
d.rectangle((70, 170, 1330, 430), fill=(15, 15, 15))
ct(d, 1400, 230, "[ ELA FALA DEMAIS ]", F, 108, (255, 225, 40))
ct(d, 1400, 60, "LEGENDA", F, 70, (30, 30, 30)); im.save(f"{D}/legenda.png")

# 5. telão: INTERVALO bar + giant audio bubble from Valdir
im = Image.new("RGB", (2400, 1080), (10, 14, 20)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 2400, 190), fill=(250, 200, 20)); ct(d, 2400, 40, "INTERVALO  •  ÁUDIO DO VALDIR", F, 110, (10, 14, 20))
d.rounded_rectangle((120, 300, 2280, 900), 90, fill=BUB)
d.ellipse((200, 420, 560, 780), fill=(250, 190, 30)); ct(d, 360, 470, "V", F, 230, (255, 255, 255), x0=200)
d.polygon([(660, 480), (660, 720), (860, 600)], fill=(84, 101, 111))
wave(d, 940, 2180, 560, 240, (150, 170, 175), 3, played=0.35, pfill=BLUE, bar=26, gap=18)
txt(d, 940, 760, "0:41 / 7:00", FB, 90, (100, 110, 115)); ticks(d, 2050, 770, 110, BLUE)
im.save(f"{D}/telao.png")

# 6. crowd texture for the stands (dots of heads + shirts)
R = random.Random(4)
im = Image.new("RGB", (2400, 600), (60, 70, 95)); d = ImageDraw.Draw(im)
cols = [(230, 40, 50), (250, 200, 20), (40, 110, 230), (255, 255, 255), (30, 160, 90), (250, 120, 30), (240, 90, 160)]
skins = [(240, 200, 170), (200, 150, 110), (150, 100, 70), (110, 70, 45)]
for row in range(10):
    for col in range(80):
        x = col * 30 + R.uniform(-4, 4) + (15 if row % 2 else 0); y = 600 - row * 60 - 10
        d.rounded_rectangle((x, y - 34, x + 24, y), 8, fill=R.choice(cols))
        d.ellipse((x + 3, y - 52, x + 21, y - 32), fill=R.choice(skins))
im.save(f"{D}/crowd.png")
print("ok")
