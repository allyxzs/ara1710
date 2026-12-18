#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL (offline, deterministic).

Draws a faithful miniature of the real dark dashboard: buoy course map with
the green (#4ade80) course line, stat cards and condition pills.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(ROOT, "assets")
BG = (6, 32, 43)
CARD = (10, 42, 52)
GREEN = (74, 222, 128)
ORANGE = (251, 146, 60)
INK = (234, 255, 242)
MUTED = (159, 216, 184)
SKY = (56, 189, 248)

BUOYS = [(0, 0), (400, 130), (860, 70), (920, -360), (430, -520), (10, -90)]
LABELS = ["Start", "Buoy 1", "Buoy 2", "Buoy 3", "Buoy 4", "Finish"]


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        for name in names + (["LiberationSans-Bold.ttf"] if bold else ["LiberationSans-Regular.ttf"]):
            path = base + name
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def course_points(box):
    x0, y0, x1, y1 = box
    xs = [p[0] for p in BUOYS]
    ys = [p[1] for p in BUOYS]
    s = min((x1 - x0) / (max(xs) - min(xs)), (y1 - y0) / (max(ys) - min(ys)))
    return [(x0 + (x - min(xs)) * s, y1 - (y - min(ys)) * s) for x, y in BUOYS]


def draw_map(d, box, swimmer_t=None):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 18, fill=(5, 26, 36), outline=(24, 80, 64), width=2)
    for gx in range(int(x0) + 56, int(x1), 56):
        d.line([(gx, y0 + 8), (gx, y1 - 8)], fill=(18, 53, 68))
    for gy in range(int(y0) + 56, int(y1), 56):
        d.line([(x0 + 8, gy), (x1 - 8, gy)], fill=(18, 53, 68))
    pts = course_points((x0 + 60, y0 + 55, x1 - 60, y1 - 55))
    d.line(pts, fill=GREEN, width=5, joint="curve")
    # current arrow
    cx, cy = x1 - 86, y0 + 62
    d.line([(cx, cy), (cx + 40, cy + 4)], fill=SKY, width=5)
    d.ellipse([cx + 34, cy - 3, cx + 48, cy + 11], fill=SKY)
    d.text((cx - 26, cy + 18), "current 0.6 km/h", font=font(14), fill=(125, 211, 252))
    d.text((x1 - 44, y0 + 16), "N ↑", font=font(17, True), fill=INK)
    for i, (x, y) in enumerate(pts):
        fill = GREEN if i in (0, len(pts) - 1) else ORANGE
        d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=fill, outline=(4, 20, 29), width=4)
        d.text((x, y), str(i), font=font(15, True), fill=(4, 20, 29), anchor="mm")
        d.text((x, y + 32 if i == len(pts) - 1 else y - 30), LABELS[i],
               font=font(15), fill=INK, anchor="mm")
    if swimmer_t is not None:
        # position along the polyline
        segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
        target = swimmer_t * sum(segs)
        for (a, b), seg in zip(zip(pts, pts[1:]), segs):
            if target <= seg:
                f = target / seg if seg else 0
                x, y = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                break
            target -= seg
        else:
            x, y = pts[-1]
        d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=GREEN, width=3)
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=INK, outline=GREEN, width=3)
    return pts


def make_print():
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img)
    d.ellipse([980, -220, 1420, 220], fill=(14, 64, 48))
    d.text((44, 36), "ARA 1710 · Open Water Swim Planner", font=font(36, True), fill=INK)
    d.text((44, 86), "Buoy course, current correction and sighting plan — before you get wet.",
           font=font(18), fill=MUTED)
    for i, lang in enumerate(("EN", "PT", "ES")):
        x = 1080 + i * 62
        d.rounded_rectangle([x, 36, x + 54, 74], 19, fill=GREEN if i == 0 else CARD)
        d.text((x + 27, 55), lang, font=font(16, True),
               fill=(4, 20, 29) if i == 0 else MUTED, anchor="mm")
    draw_map(d, (44, 130, 850, 560))
    # conditions card
    d.rounded_rectangle([874, 130, 1236, 560], 22, fill=CARD, outline=(24, 80, 64), width=2)
    d.text((900, 152), "CONDITIONS", font=font(15, True), fill=MUTED)
    rows = [("Pace", "1.90 min/100m", 0.32), ("Current", "0.6 km/h", 0.2),
            ("Wind", "14 km/h", 0.31), ("Water", "19 °C", 0.46),
            ("Visibility", "800 m", 0.27)]
    y = 196
    for label, value, frac in rows:
        d.text((900, y), label, font=font(16), fill=MUTED)
        d.text((1210, y), value, font=font(16, True), fill=INK, anchor="ra")
        d.rounded_rectangle([900, y + 26, 1210, y + 34], 4, fill=(18, 53, 68))
        d.rounded_rectangle([900, y + 26, 900 + 310 * frac, y + 34], 4, fill=GREEN)
        y += 62
    for i, label in enumerate(("Wetsuit", "Support boat")):
        x = 900 + i * 158
        d.rounded_rectangle([x, 512, x + 150, 544], 16, fill=(16, 66, 48), outline=GREEN, width=2)
        d.text((x + 75, 528), label, font=font(14, True), fill=GREEN, anchor="mm")
    stats = [("2.44 km", "Course distance"), ("48 min", "Estimated time"),
             ("95/100", "Safety · Good to go"), ("30 s", "Sight every ≈31 strokes")]
    for i, (value, label) in enumerate(stats):
        x = 44 + i * 302
        d.rounded_rectangle([x, 584, x + 286, 700], 20, fill=CARD, outline=(24, 80, 64), width=2)
        d.text((x + 22, 606), value, font=font(38, True), fill=GREEN)
        d.text((x + 22, 660), label, font=font(16), fill=MUTED)
    d.text((44, 728), "Local & private · 127.0.0.1:17100 · EN / PT / ES",
           font=font(16), fill=MUTED)
    img.save(os.path.join(ASSETS, "print.png"))


def make_gif():
    frames = []
    for i in range(24):
        img = Image.new("RGB", (720, 450), BG)
        d = ImageDraw.Draw(img)
        d.text((28, 20), "ARA 1710 · Open Water Swim Planner", font=font(22, True), fill=INK)
        draw_map(d, (28, 62, 692, 392), swimmer_t=i / 23)
        d.text((28, 408), "2.44 km · ~48 min · safety 95/100 · sight every 30 s",
               font=font(16), fill=MUTED)
        frames.append(img)
    frames[0].save(os.path.join(ASSETS, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)


if __name__ == "__main__":
    os.makedirs(ASSETS, exist_ok=True)
    make_print()
    make_gif()
    print("wrote assets/print.png and assets/demo.gif")
