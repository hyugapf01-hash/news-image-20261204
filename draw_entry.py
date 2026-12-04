#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up world news of
Friday 4 December 2026. All headlines are verified reports of that day.
Output: 1024x1024 PNG, <= 1 MiB."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 239)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (23, 42, 74)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
LIGHT = (238, 232, 220)
BLUE = (28, 90, 150)

F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B = "NotoSerif-Bold.ttf"
SERIF_BLK = "NotoSerif-Black.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_R = "NotoSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 36  # margin

def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, fnt, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.18)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + len(lines) * lh

def kicker(x, y, label, color=RED, size=21):
    d.text((x, y), label, font=font(SANS_B, size), fill=color)

def rule(x0, x1, y, width=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

# ---------- Masthead ----------
d.text((W // 2, 20), "THE WORLD TODAY", font=font(SERIF_BLK, 70),
       fill=INK, anchor="ma")
rule(MX, W - MX, 108, 3)
d.text((W // 2, 118), "F R I D A Y ,  4  D E C E M B E R  2 0 2 6",
       font=font(SANS_B, 28), fill=RED, anchor="ma")
rule(MX, W - MX, 156, 2)

# ---------- Lead story: Kyiv ----------
y = 172
kicker(MX, y, "UKRAINE  •  WAR IN EUROPE")
px0, py0, px1, py1 = 700, 172, W - MX, 378
d.rectangle([px0, py0, px1, py1], fill=NAVY)
# skyline silhouette with a blast star over it
base = py1 - 40
for bx, bw, bh in [(712, 34, 70), (752, 26, 110), (784, 40, 60),
                   (830, 30, 95), (866, 36, 55), (908, 30, 85), (944, 30, 62)]:
    d.rectangle([bx, base - bh, bx + bw, base], fill=(12, 24, 46))
cx, cy, r = 844, py0 + 62, 26
pts = []
for i in range(16):
    ang = math.pi / 2 + i * math.pi / 8
    rr = r if i % 2 == 0 else r * 0.45
    pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
d.polygon(pts, fill=GOLD)
d.text(((px0 + px1) // 2, py1 - 34), "KYIV",
       font=font(SANS_B, 19), fill=(220, 220, 210), anchor="ma")
head = wrap("Russian strikes hit Kyiv for a third straight day",
            font(SERIF_B, 52), 640)
text_block(MX, y + 32, head, font(SERIF_B, 52), leading=58)
deck = wrap("A missile strikes a shopping mall; at least five killed "
            "and an opera house damaged.",
            font(SANS_R, 26), 640)
text_block(MX, y + 32 + len(head) * 58 + 10, deck,
           font(SANS_R, 26), leading=32)
rule(MX, W - MX, 414, 2)

# ---------- Story columns ----------
def icon_chip(x, y):
    d.rectangle([x, y, x + 84, y + 56], fill=INK)
    d.rectangle([x + 18, y + 12, x + 66, y + 44], fill=(60, 60, 60))
    d.text((x + 42, y + 18), "CHIP", font=font(SANS_B, 16), fill=PAPER, anchor="ma")
    for i in range(4):
        d.line([(x + 24 + i * 12, y), (x + 24 + i * 12, y + 10)], fill=INK, width=3)
        d.line([(x + 24 + i * 12, y + 46), (x + 24 + i * 12, y + 56)], fill=INK, width=3)

def icon_sun(x, y):
    d.rectangle([x, y, x + 84, y + 56], fill=(196, 110, 20))
    cx, cy = x + 42, y + 28
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(255, 222, 89))
    for i in range(8):
        ang = i * math.pi / 4
        d.line([(cx + 19 * math.cos(ang), cy - 19 * math.sin(ang)),
                (cx + 25 * math.cos(ang), cy - 25 * math.sin(ang))],
               fill=(255, 222, 89), width=3)

def icon_parliament(x, y):
    d.rectangle([x, y, x + 84, y + 56], fill=BLUE)
    d.polygon([(x + 42, y + 6), (x + 74, y + 30), (x + 10, y + 30)], fill=PAPER)
    d.rectangle([x + 14, y + 34, x + 70, y + 50], fill=PAPER)
    for i in range(3):
        d.rectangle([x + 20 + i * 18, y + 36, x + 30 + i * 18, y + 48], fill=BLUE)

def icon_storm(x, y):
    d.rectangle([x, y, x + 84, y + 56], fill=LIGHT)
    d.ellipse([x + 14, y + 6, x + 46, y + 30], fill=GREY)
    d.ellipse([x + 34, y + 10, x + 68, y + 34], fill=(120, 118, 112))
    for i in range(3):
        d.line([(x + 22 + i * 16, y + 34), (x + 18 + i * 16, y + 50)],
               fill=BLUE, width=3)

def story_col(x, w, y, kick, title, deck_text, icon):
    kicker(x, y, kick)
    t = wrap(title, font(SERIF_B, 32), w)
    yy = text_block(x, y + 30, t, font(SERIF_B, 32), leading=36)
    dd = wrap(deck_text, font(SANS_R, 20), w - 104)
    end = text_block(x, yy + 8, dd, font(SANS_R, 20), leading=25)
    icon(x + w - 88, yy + 6)
    return max(end, yy + 6 + 56)

# ---------- Row 2 ----------
y2 = 430
b1 = story_col(MX, 460, y2, "UNITED STATES  •  TECH",
               "Nvidia chief grilled by Senate",
               "Huang faces senators as the DOJ subpoenas Nvidia over chip smuggling.",
               icon_chip)
b2 = story_col(W // 2 + 24, 460, y2, "CLIMATE  •  WEATHER",
               "Strongest El Niño ever set to peak",
               "The strongest El Niño on record, peaking December–January, the UN says.",
               icon_sun)
d.line([(W // 2, y2), (W // 2, max(b1, b2))], fill=LIGHT, width=2)
rule(MX, W - MX, max(b1, b2) + 10, 2)

# ---------- Row 3 ----------
y3 = max(b1, b2) + 24
b3 = story_col(MX, 460, y3, "INDIA  •  PARLIAMENT",
               "India passes women's reservation bill",
               "Parliament passes women's reservation and Delimitation Bills: 850 seats, 33% quota.",
               icon_parliament)
b4 = story_col(W // 2 + 24, 460, y3, "GAZA  •  STORM",
               "Gaza storm kills a five-year-old",
               "A storm kills a five-year-old and damages shelters of about 5,000 displaced families.",
               icon_storm)
d.line([(W // 2, y3), (W // 2, max(b3, b4))], fill=LIGHT, width=2)
rule(MX, W - MX, max(b3, b4) + 10, 2)

# ---------- Also today strip ----------
y = max(b3, b4) + 24
d.text((MX, y), "ALSO TODAY", font=font(SANS_B, 20), fill=RED)
rule(MX, W - MX, y + 26, 1, GREY)
items = [
    ("SUDAN", "UAE withdraws from the Quad on Sudan."),
    ("TURKEY", "Magnitude 5.5 earthquake strikes Çorum province."),
    ("CHINA", "Kim Jong Un wraps Beijing state visit, visits Tianjin."),
    ("AFRICA", "UN seeks $2.8 billion to tackle hunger in the Horn of Africa."),
    ("MATHS", "AI-assisted proof of the Riemann Hypothesis; Clay Institute weighs the $1M prize."),
    ("ROBOT", "Japanese robot solves a Rubik's Cube in 0.081 seconds, a world record."),
    ("CHESS", "Gukesh draws game 7 of the World Chess Championship vs Sindarov in Geneva."),
    ("MUSIC", "Bad Bunny tops Spotify 2026 with about 20 billion streams."),
    ("NORWAY", "Ruling party moves to axe the Nobel Peace Prize committee chief."),
]
col_w = (W - 2 * MX) // 3
row_h = 42
for i, (tag, txt) in enumerate(items):
    cx = MX + (i % 3) * col_w
    cy = y + 34 + (i // 3) * row_h
    d.text((cx, cy), tag, font=font(SANS_B, 15), fill=RED)
    lines = wrap(txt, font(SANS_R, 14), col_w - 14)
    text_block(cx, cy + 17, lines[:2], font(SANS_R, 14), leading=16)

img.save("/home/hatch/workspace/makefun/news-image-20261204-build/entry.png",
         "PNG", optimize=True)
import os
print("saved", os.path.getsize("/home/hatch/workspace/makefun/news-image-20261204-build/entry.png"), "bytes")
print("row2 bottom", max(b1, b2), "row3 bottom", max(b3, b4), "strip top", y)
