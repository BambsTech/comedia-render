# Paper/photo prop textures for EP02 (PIL). Output: ep02_nome/tex/*.png
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = "/Users/mattbamber/Work/comedia-br/ep02_nome/tex"
os.makedirs(OUT, exist_ok=True)
F = "/System/Library/Fonts/"
def font(name, size, idx=0): return ImageFont.truetype(F + name, size, index=idx)
TIMES, HELV, COUR = "Times.ttc", "HelveticaNeue.ttc", "Courier.ttc"
random.seed(4)


def grain(im, amt=10):
    px = im.load()
    for _ in range(im.width * im.height // 6):
        x, y = random.randrange(im.width), random.randrange(im.height)
        r, g, b = px[x, y][:3]; d = random.randint(-amt, amt)
        px[x, y] = (max(0, min(255, r + d)), max(0, min(255, g + d)), max(0, min(255, b + d)))
    return im


def center(d, y, text, f, fill, W):
    w = d.textlength(text, font=f); d.text(((W - w) / 2, y), text, font=f, fill=fill)


# envelope
W, H = 1400, 800
im = Image.new("RGB", (W, H), (236, 226, 204)); d = ImageDraw.Draw(im)
d.rectangle([W - 260, 50, W - 70, 270], outline=(150, 40, 40), width=6)
d.text((W - 238, 120), "CORREIOS", font=font(HELV, 26, 1), fill=(150, 40, 40))
d.text((360, 360), "MORADOR", font=font(COUR, 120, 1), fill=(25, 25, 30))
d.text((360, 520), "Rua das Acácias, 14", font=font(COUR, 64), fill=(25, 25, 30))
d.text((360, 600), "01234-000  São Paulo - SP", font=font(COUR, 52), fill=(25, 25, 30))
grain(im).save(f"{OUT}/envelope.png")

# dental x-ray
W, H = 1200, 800
im = Image.new("RGB", (W, H), (8, 12, 22)); d = ImageDraw.Draw(im)
for row, (cy, sign) in enumerate([(300, 1), (520, -1)]):
    for i in range(12):
        x = 110 + i * 82; h = 150 + (25 if 3 < i < 8 else 0)
        y0 = cy - (h if sign > 0 else 0); y1 = cy + (0 if sign > 0 else h)
        d.rounded_rectangle([x, y0, x + 66, y1], radius=26, fill=(205, 215, 230))
        rx = x + 20; ry0 = y0 - 120 if sign > 0 else y1; ry1 = y0 if sign > 0 else y1 + 120
        d.rounded_rectangle([rx, ry0, rx + 26, ry1], radius=12, fill=(120, 135, 160))
        if random.random() < 0.25: d.ellipse([x + 18, cy - 50 * sign - 18, x + 48, cy - 50 * sign + 12], fill=(255, 255, 255))
im = im.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(im)
d.text((40, 30), "VALDIR S.   38a   PANORÂMICA", font=font(HELV, 36, 1), fill=(200, 210, 230))
im.save(f"{OUT}/xray.png")

# birth certificate
W, H = 1200, 1600
im = Image.new("RGB", (W, H), (242, 234, 214)); d = ImageDraw.Draw(im)
d.rectangle([40, 40, W - 40, H - 40], outline=(120, 90, 50), width=8)
d.rectangle([62, 62, W - 62, H - 62], outline=(160, 130, 80), width=3)
center(d, 130, "REPÚBLICA FEDERATIVA DO BRASIL", font(TIMES, 46, 1), (60, 45, 30), W)
center(d, 220, "CERTIDÃO DE", font(TIMES, 120, 1), (40, 30, 20), W)
center(d, 360, "NASCIMENTO", font(TIMES, 120, 1), (40, 30, 20), W)
d.text((130, 600), "NOME", font=font(TIMES, 40), fill=(90, 70, 50))
d.text((130, 650), "VALDIR", font=font(TIMES, 150, 1), fill=(20, 15, 10))
for i, (k, v) in enumerate([("NASCIMENTO", "12 / 03 / 1987"), ("LOCAL", "São Paulo - SP"),
                            ("PAI", "Valdemar"), ("MÃE", "Dona Cida")]):
    d.text((130, 900 + i * 120), k, font=font(TIMES, 36), fill=(90, 70, 50))
    d.text((130, 945 + i * 120), v, font=font(TIMES, 56), fill=(30, 22, 15))
d.ellipse([W - 360, H - 380, W - 140, H - 160], outline=(150, 40, 40), width=8)
center(d, H - 300, "", font(TIMES, 30), (0, 0, 0), W)
grain(im).save(f"{OUT}/certidao.png")

# house number plate
im = Image.new("RGB", (400, 300), (30, 34, 40)); d = ImageDraw.Draw(im)
center(d, 20, "14", font(HELV, 230, 1), (235, 230, 215), 400)
im.save(f"{OUT}/numero14.png")

# school photo: crop of Valdir's grin render on a classic blue studio backdrop
src = "/Users/mattbamber/Work/comedia-br/bl_test/grin_v12.png"
if os.path.exists(src):
    g = Image.open(src).convert("RGB")
    face = g.crop((200, 380, 500, 780)).resize((600, 800))
    im = Image.new("RGB", (760, 1000), (245, 245, 240))
    bg = Image.new("RGB", (600, 800), (70, 120, 190)); im.paste(bg, (80, 60)); im.paste(face, (80, 60))
    d = ImageDraw.Draw(im); center(d, 885, "ESCOLA ESTADUAL  •  1995", font(HELV, 40, 1), (40, 40, 50), 760)
    im.save(f"{OUT}/foto_escola.png")
print("ok", os.listdir(OUT))
