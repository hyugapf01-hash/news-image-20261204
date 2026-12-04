#!/usr/bin/env python3
"""Render the front page of THE WORLD DAILY for Friday, 4 December 2026.

A single-file newspaper generator: everything is drawn with Pillow, no
network calls, no templates. Run it from the repo root and it drops
entry.png next to itself.
"""

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- canvas
PAGE = 1024
MARGIN = 46
PAPER = (244, 238, 222)      # warm newsprint
INK = (24, 24, 22)
SOFT_INK = (74, 70, 62)
RULE = (24, 24, 22)
ACCENT = (158, 32, 28)      # deep editorial red, used sparingly
SKY_TOP = (58, 74, 96)
SKY_LOW = (214, 196, 168)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(path, size):
    """Font loader with a forgiving fallback to Pillow's built-in font."""
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(canvas, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if canvas.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(canvas, y, text, font, fill=INK):
    """Draw one line centred on the page; returns the next free y."""
    w = canvas.textlength(text, font=font)
    canvas.text(((PAGE - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 4


def draw_block(canvas, x, y, text, font, width, fill=INK, leading=1.28):
    """Draw wrapped paragraph text; returns the y just below the block."""
    for line in wrap_text(canvas, text, font, width):
        canvas.text((x, y), line, font=font, fill=fill)
        y += int(font.size * leading)
    return y


def rule(canvas, y, weight=2, x0=None, x1=None):
    """A horizontal rule across the text column."""
    x0 = MARGIN if x0 is None else x0
    x1 = PAGE - MARGIN if x1 is None else x1
    canvas.line([(x0, y), (x1, y)], fill=RULE, width=weight)


# ---------------------------------------------------------------- masthead
def masthead(canvas):
    name = load(SERIF_BOLD, 74)
    draw_centered(canvas, 26, "THE WORLD DAILY", name)
    rule(canvas, 116, 3)
    rule(canvas, 122, 1)

    meta = load(SANS_BOLD, 17)
    canvas.text((MARGIN, 132), "WORLD EDITION", font=meta, fill=SOFT_INK)
    right = "No. 338  •  ONE EDITION A DAY"
    w = canvas.textlength(right, font=meta)
    canvas.text((PAGE - MARGIN - w, 132), right, font=meta, fill=SOFT_INK)

    date_font = load(SERIF_BOLD, 30)
    draw_centered(canvas, 158, "FRIDAY, 4 DECEMBER 2026", date_font, fill=ACCENT)
    rule(canvas, 204, 1)


# ---------------------------------------------------------------- lead art
def skyline_panel(canvas, x, y, w, h):
    """A dusk city skyline with two smoke columns over the rooftops."""
    canvas.rectangle([x, y, x + w, y + h], fill=SKY_TOP)
    # sunset band
    for i in range(40):
        tone = int(58 + i * 2.6)
        canvas.line([(x, y + h - 70 + i), (x + w, y + h - 70 + i)],
                    fill=(tone, tone - 8, 96 - i))
    # rooftops, near to far
    far = [(0, 108, 84, 52), (96, 82, 120, 78), (228, 100, 70, 60),
           (312, 74, 96, 86), (420, 104, 78, 56), (512, 86, 110, 74),
           (636, 108, 66, 52), (716, 78, 104, 82), (834, 102, 98, 58)]
    for bx, by, bw, bh in far:
        canvas.rectangle([x + bx, y + by, x + bx + bw, y + h],
                         fill=(40, 48, 64))
    # lit windows, sparse and warm
    import random
    rng = random.Random(4122026)
    for _ in range(56):
        wx = x + rng.randint(8, w - 14)
        wy = y + rng.randint(82, h - 18)
        canvas.rectangle([wx, wy, wx + 5, wy + 7], fill=(232, 190, 110))
    # smoke plumes: staggered, overlapping puffs so the column reads as
    # drifting smoke rather than one smooth balloon shape
    for cx, base in ((x + 300, y + h - 70), (x + 640, y + h - 64)):
        for step in range(6):
            r = 9 + step * 4
            drift = (step % 2) * 12 - 6
            cy = base - step * 10
            canvas.ellipse([cx + drift - r, cy - r, cx + drift + r, cy + r],
                           fill=(118, 112, 104))
            canvas.ellipse([cx - drift - r + 6, cy - r + 4,
                            cx - drift + r + 6, cy + r + 4],
                           fill=(128, 122, 114))
    canvas.rectangle([x, y, x + w, y + h], outline=INK, width=2)


# ---------------------------------------------------------------- stories
def lead_story(canvas):
    head = load(SERIF_BOLD, 44)
    y = draw_block(canvas, MARGIN, 216, "Russian strikes hit Kyiv for a "
                   "third straight day", head, PAGE - 2 * MARGIN, leading=1.08)
    deck = load(SERIF_ITALIC, 21)
    y = draw_block(canvas, MARGIN, y + 6,
                   "Missile hits a shopping mall — at least 5 killed; "
                   "opera house damaged", deck, PAGE - 2 * MARGIN,
                   fill=SOFT_INK, leading=1.25)
    panel_y = y + 12
    skyline_panel(canvas, MARGIN, panel_y, PAGE - 2 * MARGIN, 150)
    cap = load(SANS, 15)
    canvas.text((MARGIN, panel_y + 158),
                "Smoke rises over Kyiv after a missile strike on a shopping "
                "mall. — Photo: wire services",
                font=cap, fill=SOFT_INK)
    return panel_y + 184


def column_story(canvas, x, y, width, kicker, headline, body):
    """One column: red kicker, bold headline, short body, thin divider."""
    kick = load(SANS_BOLD, 15)
    canvas.text((x, y), kicker.upper(), font=kick, fill=ACCENT)
    head = load(SERIF_BOLD, 22)
    y = draw_block(canvas, x, y + 24, headline, head, width, leading=1.12)
    body_font = load(SANS, 15)
    y = draw_block(canvas, x, y + 6, body, body_font, width, leading=1.32)
    return y


def middle_columns(canvas, y):
    col_w = 292
    gap = 24
    stories = [
        ("Washington",
         "Senate grills Nvidia chief; DOJ subpoenas chipmaker",
         "Jensen Huang faced US senators over AI chip exports, as the "
         "Justice Department opened a subpoena probe into alleged "
         "smuggling."),
        ("Climate",
         "Strongest El Niño on record set to peak Dec–Jan",
         "The UN says the strongest El Niño ever recorded is set to peak "
         "between December and January, raising the odds of extreme "
         "weather worldwide."),
        ("New Delhi",
         "India passes women's quota and 850-seat Bills",
         "Parliament cleared the women's reservation and Delimitation "
         "Bills, fixing the Lok Sabha at 850 seats with a 33% quota for "
         "women."),
    ]
    bottom = y
    for i, (kick, head, body) in enumerate(stories):
        x = MARGIN + i * (col_w + gap)
        end = column_story(canvas, x, y, col_w, kick, head, body)
        bottom = max(bottom, end)
        if i < 2:
            vx = x + col_w + gap // 2
            canvas.line([(vx, y), (vx, bottom)], fill=(180, 174, 158), width=1)
    return bottom


def gaza_strip(canvas, y):
    rule(canvas, y, 1)
    head = load(SERIF_BOLD, 23)
    y = draw_block(canvas, MARGIN, y + 10,
                   "Gaza storm kills a five-year-old; shelters of ~5,000 "
                   "displaced families damaged",
                   head, PAGE - 2 * MARGIN, leading=1.1)
    rule(canvas, y + 8, 1)
    return y + 18


def also_today(canvas, y):
    title = load(SANS_BOLD, 17)
    canvas.text((MARGIN, y), "ALSO TODAY", font=title, fill=ACCENT)
    rule(canvas, y + 26, 1)
    briefs = [
        "UAE withdraws from the Quad on Sudan",
        "Magnitude 5.5 quake in Turkey's Çorum province",
        "Kim Jong Un wraps Beijing state visit (Tianjin)",
        "UN seeks $2.8bn for hunger in the Horn of Africa",
        "AI-assisted proof of the Riemann Hypothesis — Clay Institute "
        "weighing the $1M prize",
        "Japanese robot solves a Rubik's Cube in 0.081s — world record",
        "Gukesh draws game 7 vs Sindarov in Geneva",
        "Bad Bunny tops Spotify 2026 with ~20bn streams",
        "Norway ruling party moves to axe the Nobel Peace Prize "
        "committee chief",
    ]
    font = load(SANS, 15)
    bullet = load(SANS_BOLD, 15)
    half = (len(briefs) + 1) // 2
    col_w = (PAGE - 2 * MARGIN - 30) // 2
    yy = y + 38
    for col in range(2):
        cy = yy
        for item in briefs[col * half:(col + 1) * half]:
            canvas.text((MARGIN + col * (col_w + 30), cy), "•",
                        font=bullet, fill=ACCENT)
            cy = draw_block(canvas, MARGIN + col * (col_w + 30) + 18, cy,
                            item, font, col_w - 18, leading=1.3)
            cy += 2
    return yy


# ---------------------------------------------------------------- assemble
def build_front_page():
    sheet = Image.new("RGB", (PAGE, PAGE), PAPER)
    canvas = ImageDraw.Draw(sheet)
    masthead(canvas)
    y = lead_story(canvas)
    rule(canvas, y + 2, 1)
    y = middle_columns(canvas, y + 12)
    y = gaza_strip(canvas, y + 8)
    also_today(canvas, y + 2)

    foot = load(SANS, 14)
    note = "THE WORLD DAILY  •  FRIDAY, 4 DECEMBER 2026  •  Printed from verified wire reports"
    w = canvas.textlength(note, font=foot)
    canvas.text(((PAGE - w) / 2, PAGE - 30), note, font=foot, fill=SOFT_INK)
    return sheet


if __name__ == "__main__":
    front = build_front_page()
    front.save("entry.png", optimize=True)
    print("wrote entry.png", front.size)
