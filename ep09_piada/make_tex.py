import random, math
from PIL import Image, ImageDraw, ImageFont
R = random.Random(9)
F = "/System/Library/Fonts/Supplemental/Arial Black.ttf"
def font(s): return ImageFont.truetype(F, s)
# city view through the window (day): sky gradient + skyline blocks with windows
W, H = 1600, 1000
im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=(int(120 + 90 * t), int(180 + 50 * t), int(235 + 10 * t)))
x = 0
while x < W:
    w = R.randint(90, 200); h = R.randint(250, 720); c = R.choice([(170, 180, 195), (150, 160, 178), (200, 195, 185), (130, 145, 165)])
    d.rectangle([x, H - h, x + w, H], fill=c)
    for wy in range(H - h + 20, H - 10, 34):
        for wx in range(x + 12, x + w - 16, 26): d.rectangle([wx, wy, wx + 12, wy + 18], fill=(95, 120, 150))
    x += w + R.randint(-20, 10)
im.save("city.png")
# night version
im2 = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im2)
for y in range(H):
    t = y / H; d.line([(0, y), (W, y)], fill=(int(10 + 20 * t), int(14 + 25 * t), int(40 + 40 * t)))
R.seed(9); x = 0
while x < W:
    w = R.randint(90, 200); h = R.randint(250, 720); R.choice([0, 1, 2, 3])
    d.rectangle([x, H - h, x + w, H], fill=(18, 22, 35))
    for wy in range(H - h + 20, H - 10, 34):
        for wx in range(x + 12, x + w - 16, 26):
            if R.random() < 0.35: d.rectangle([wx, wy, wx + 12, wy + 18], fill=(255, 210, 120))
    x += w + R.randint(-20, 10)
im2.save("city_night.png")
# whiteboard: joke explained as a diagram
def board(path, n=1):
    im = Image.new("RGB", (1600, 1000), (246, 246, 242)); d = ImageDraw.Draw(im)
    blk, red, blu = (25, 25, 30), (200, 30, 30), (30, 70, 180)
    d.text((60, 40), "A PIADA", font=font(90), fill=blk)
    boxes = [(80, 260, "PAVÊ"), (620, 260, "OU"), (1080, 260, "PRA COMER?")]
    for bx, by, tx in boxes:
        d.rounded_rectangle([bx, by, bx + 420, by + 170], 20, outline=blu, width=10)
        d.text((bx + 30, by + 45), tx, font=font(62 if len(tx) < 6 else 50), fill=blu)
    for a, b in ((500, 345), (1040, 345)):
        d.line([(a, b), (a + 110, b)], fill=red, width=10); d.polygon([(a + 120, b), (a + 90, b - 22), (a + 90, b + 22)], fill=red)
    d.text((140, 520), "PAVÊ = PAVÊ", font=font(70), fill=blk)
    d.text((140, 640), "PAVÊ ≈ PRA VER", font=font(70), fill=red)
    d.ellipse([1050, 520, 1450, 900], outline=red, width=12)
    d.text((1120, 640), "HA HA", font=font(90), fill=red)
    d.line([(820, 760), (1040, 720)], fill=red, width=10)
    d.text((130, 800), "= ENGRAÇADO", font=font(80), fill=blk)
    im.save(path)
board("board.png")
# extra scribble sheets for the 10-years wall
for k in range(4):
    im = Image.new("RGB", (900, 700), (238, 236, 225)); d = ImageDraw.Draw(im)
    for i in range(7):
        x0, y0 = R.randint(20, 600), R.randint(20, 520)
        d.rounded_rectangle([x0, y0, x0 + R.randint(160, 280), y0 + R.randint(80, 150)], 12, outline=(30, 70, 180), width=7)
        d.line([(x0 + 100, y0 + 60), (R.randint(20, 880), R.randint(20, 680))], fill=(200, 30, 30), width=6)
    d.text((40, 30), R.choice(["PAVÊ?", "HA HA", "PRA VER", "RIAM"]), font=font(80), fill=(25, 25, 30))
    im.save(f"sheet{k}.png")
# cobweb with alpha
S = 1024; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
cx, cy = 0, 0; col = (235, 235, 235, 230)
angs = [math.radians(a) for a in range(0, 91, 11)]
for a in angs: d.line([(cx, cy), (cx + S * 1.4 * math.cos(a), cy + S * 1.4 * math.sin(a))], fill=col, width=4)
for r in range(70, 1400, 85):
    pts = [(cx + r * math.cos(a) * (0.95 + 0.08 * R.random()), cy + r * math.sin(a) * (0.95 + 0.08 * R.random())) for a in angs]
    d.line(pts, fill=col, width=3)
im.save("cobweb.png")
