#!/usr/bin/env python3
"""Draw the 5 Dec 2026 world-news broadsheet poster, 1024x1024 PNG.
Programmatic drawing with real fonts: no AI-image text, nothing garbled.
Deterministic: same input -> same bytes (PIL PNG, no timestamps)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (24, 24, 22)
RED = (178, 34, 34)
DARKRED = (140, 20, 20)
NAVY = (31, 58, 95)
GOLD = (176, 141, 60)
GREY = (105, 100, 90)
LIGHT = (232, 226, 212)
BLUE = (43, 96, 140)
GREEN = (46, 110, 62)
ORANGE = (198, 96, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def centre(d, cx, y, s, font, fill=INK):
    d.text((cx, y), s, font=font, fill=fill, anchor="ma")


def rule(d, x0, y, x1, wdt=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin

# ---------- masthead ----------
centre(d, W // 2, 14, "THE WORLD IN ONE DAY", F(SERIF, 58), INK)
rule(d, M, 84, W - M, 3)
centre(d, W // 2, 92, "SATURDAY  5  DECEMBER  2026", F(SANS, 30), RED)
centre(d, W // 2, 128, "ONE DAY  •  ONE IMAGE  •  ALL THE NEWS THAT MATTERED",
       F(SANS_R, 15), GREY)
rule(d, M, 152, W - M, 3)

# ---------- lead panel: Bitcoin ----------
LX, LY, LW, LH = M, 164, W - 2 * M, 252
d.rectangle([LX, LY, LX + LW, LY + LH], outline=INK, width=3)
d.rectangle([LX, LY, LX + LW, LY + 34], fill=NAVY)
text(d, (LX + 12, LY + 5), "LEAD STORY  •  MARKETS", F(SANS, 19), (255, 255, 255))
# left: headline + standfirst
HX, HY = LX + 16, LY + 48
for i, ln in enumerate(wrap(d, "BITCOIN CRASHES BELOW $50,000", F(SERIF, 44), 560)):
    text(d, (HX, HY + i * 52), ln, F(SERIF, 44))
sub = ("First time since 2024. Down more than 60% from its October peak "
       "near $126,000, as fears that AI advances could one day crack "
       "crypto encryption rattle markets.")
sy = HY + 112
for i, ln in enumerate(wrap(d, sub, F(SERIF_R, 19), 540)):
    text(d, (HX, sy + i * 25), ln, F(SERIF_R, 19))
# right: chart
CX0, CY0, CW, CHH = LX + 600, LY + 52, 340, 150
d.rectangle([CX0, CY0, CX0 + CW, CY0 + CHH], fill=(255, 255, 255), outline=INK, width=2)
for gy in range(1, 4):
    y = CY0 + gy * CHH // 4
    d.line([(CX0, y), (CX0 + CW, y)], fill=(220, 220, 220), width=1)
pts = [(CX0 + 8, CY0 + 18), (CX0 + 70, CY0 + 30), (CX0 + 130, CY0 + 55),
       (CX0 + 190, CY0 + 52), (CX0 + 240, CY0 + 92), (CX0 + 290, CY0 + 118),
       (CX0 + CW - 8, CY0 + 132)]
d.line(pts, fill=RED, width=5, joint="curve")
d.ellipse([pts[-1][0] - 6, pts[-1][1] - 6, pts[-1][0] + 6, pts[-1][1] + 6], fill=RED)
text(d, (CX0 + 8, CY0 + 2), "OCT  $126,000", F(SANS, 13), GREY)
text(d, (CX0 + CW - 8, CY0 + CHH - 20), "NOW  $49,600", F(SANS, 15), RED, anchor="ra")
# big red down arrow + -60%
text(d, (CX0 + 6, CY0 + CHH + 8), "▼  −60%  SINCE OCTOBER", F(SANS, 18), DARKRED)

# ---------- grid: 6 panels, 3 x 2 ----------
GX, GY = M, 432
GW, GH = (W - 2 * M - 2 * 14) // 3, 188
GAP = 14
panels = [
    ("LEBANON", RED, "beirut",
     "Grenade wounds 3 soldiers near Beirut airport",
     "Hezbollah protests flare; army opens inquiry"),
    ("UNITED STATES", NAVY, "gavel",
     "Ex-Trump adviser Bolton jailed 6 months over classified files",
     "Fined $2.25m; due to surrender in February"),
    ("UNITED STATES", NAVY, "scales",
     "Top court clears Fort Hood firing-squad execution",
     "Set for today; Nidal Hasan killed 13 in 2009"),
    ("INDIA", GREEN, "parliament",
     "Parliament passes women's quota and delimitation bills",
     "33% of seats reserved for women"),
    ("ASIA", BLUE, "train",
     "Kim ends first state visit to China and heads home",
     "First state visit by a North Korean leader in 44 years"),
    ("SPORT  •  CRICKET", ORANGE, "cricket",
     "Ashes: England 213–8 in 40° Adelaide heat",
     "Australia made 371; Stokes 45*, Archer 5–53"),
]
for i, (kick, col, scene, head, detail) in enumerate(panels):
    px = GX + (i % 3) * (GW + GAP)
    py = GY + (i // 3) * (GH + GAP)
    d.rectangle([px, py, px + GW, py + GH], outline=INK, width=2)
    d.rectangle([px, py, px + GW, py + 26], fill=col)
    text(d, (px + 8, py + 4), kick, F(SANS, 14), (255, 255, 255))
    # scene strip
    sx, sy, sw, sh = px + 8, py + 34, GW - 16, 48
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=LIGHT, outline=(200, 192, 172))
    cx, cy = sx + sw // 2, sy + sh // 2
    if scene == "beirut":
        d.polygon([(cx - 52, sy + sh - 8), (cx + 52, sy + sh - 8), (cx + 40, sy + 18),
                   (cx - 40, sy + 18)], fill=(120, 120, 118))
        for k, (ox, oy, r) in enumerate([(0, -14, 16), (-16, -4, 11), (16, -4, 11), (0, 6, 9)]):
            d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=(232, 122, 32))
        d.ellipse([cx - 6, cy - 20, cx + 6, cy - 8], fill=(255, 210, 90))
    elif scene == "gavel":
        d.rectangle([cx - 46, cy - 16, cx + 46, cy - 2], fill=(120, 82, 40))
        d.rectangle([cx - 8, cy - 2, cx + 8, cy + 22], fill=(90, 60, 28))
        d.rectangle([cx - 34, cy + 22, cx + 34, cy + 28], fill=(70, 46, 22))
    elif scene == "scales":
        d.line([(cx, cy - 24), (cx, cy + 22)], fill=INK, width=4)
        d.line([(cx - 34, cy - 18), (cx + 34, cy - 18)], fill=INK, width=4)
        for sgn in (-1, 1):
            d.line([(cx + sgn * 34, cy - 18), (cx + sgn * 22, cy + 6)], fill=INK, width=2)
            d.line([(cx + sgn * 34, cy - 18), (cx + sgn * 46, cy + 6)], fill=INK, width=2)
            d.arc([cx + sgn * 34 - 12, cy - 2, cx + sgn * 34 + 12, cy + 16],
                  0, 180, fill=INK, width=3)
        d.rectangle([cx - 18, cy + 22, cx + 18, cy + 27], fill=INK)
    elif scene == "parliament":
        d.polygon([(cx - 30, cy - 8), (cx, cy - 26), (cx + 30, cy - 8)], fill=GOLD)
        d.rectangle([cx - 40, cy - 8, cx + 40, cy + 24], fill=(210, 200, 175))
        for k in range(-2, 3):
            d.rectangle([cx + k * 16 - 3, cy - 4, cx + k * 16 + 3, cy + 24], fill=INK)
        d.rectangle([cx - 48, cy + 24, cx + 48, cy + 28], fill=INK)
    elif scene == "train":
        d.rounded_rectangle([cx - 52, cy - 20, cx + 52, cy + 20], 8, fill=NAVY)
        for k in range(-1, 2):
            d.rectangle([cx + k * 34 - 12, cy - 12, cx + k * 34 + 12, cy + 2],
                        fill=(200, 225, 245))
        d.ellipse([cx - 44, cy + 8, cx - 30, cy + 18], fill=(255, 220, 90))
        d.ellipse([cx + 30, cy + 8, cx + 44, cy + 18], fill=(255, 220, 90))
        d.line([(sx, sy + sh - 4), (sx + sw, sy + sh - 4)], fill=INK, width=3)
    elif scene == "cricket":
        # bat: tilted blade + handle
        d.polygon([(cx - 38, cy + 6), (cx + 6, cy - 24), (cx + 22, cy - 12),
                   (cx - 22, cy + 18)], fill=(150, 105, 50))
        d.line([(cx + 14, cy - 18), (cx + 34, cy - 32)], fill=(150, 105, 50), width=7)
        d.ellipse([cx - 14, cy + 6, cx + 14, cy + 28], fill=RED)
        d.line([(cx - 14, cy + 17), (cx + 14, cy + 17)], fill=(255, 255, 255), width=2)
        for k in range(3):
            d.line([(cx + 52 + k * 7, cy - 20), (cx + 52 + k * 7, cy + 24)],
                   fill=(200, 170, 90), width=4)
        d.line([(cx + 50, cy - 22), (cx + 68, cy - 22)], fill=(200, 170, 90), width=3)
    # headline
    hy = py + 90
    hlines = wrap(d, head, F(SERIF, 16), GW - 16)
    for j, ln in enumerate(hlines):
        text(d, (px + 8, hy + j * 20), ln, F(SERIF, 16))
    dy = hy + len(hlines) * 20 + 5
    for j, ln in enumerate(wrap(d, detail, F(SANS_R, 13), GW - 16)):
        text(d, (px + 8, dy + j * 16), ln, F(SANS_R, 13), GREY)

# ---------- AND ALSO strip ----------
AX, AY = M, GY + 2 * GH + GAP + 8
d.rectangle([AX, AY, AX + W - 2 * M, AY + 128], outline=INK, width=2)
d.rectangle([AX, AY, AX + W - 2 * M, AY + 28], fill=INK)
text(d, (AX + 10, AY + 4), "AND ALSO", F(SANS, 18), (255, 255, 255))
also = [
    ("CHESS", "Gukesh–Sindarov Game 9 drawn; Sindarov leads 5½–3½"),
    ("ROME", "India's Suruchi Singh takes ISSF World Cup bronze in 10m air pistol"),
    ("SKY", "Crescent Moon meets Venus in the dawn sky"),
    ("GAMING", "Fortnite closes Chapter 7 with its “Out of Time” live event tonight"),
]
for i, (kick, line) in enumerate(also):
    y = AY + 34 + i * 23
    text(d, (AX + 10, y), kick + "  —  ", F(SANS, 15), RED)
    w0 = d.textlength(kick + "  —  ", font=F(SANS, 15))
    text(d, (AX + 10 + w0, y), line, F(SERIF_R, 15))

# ---------- footer ----------
FY = AY + 128 + 12
rule(d, M, FY, W - M, 2)
centre(d, W // 2, FY + 8,
       "Sources: Wall Street Journal  •  BBC  •  Al Jazeera  •  Reuters  •  AP  •  IANS",
       F(SANS_R, 13), GREY)
centre(d, W // 2, FY + 28, "THE WORLD IN ONE DAY  —  SATURDAY 5 DECEMBER 2026",
       F(SANS, 13), INK)

out = os.environ.get("OUT", "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes,", img.size)
