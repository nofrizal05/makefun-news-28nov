#!/usr/bin/env python3
"""Build the front-page image for 28 November 2026.

Draws a one-image newspaper front page ("The World in One Day") with
Pillow and saves it as entry.png next to this script. Run locally only;
the entry itself is shipped as entry.png and copied by main.py, because
the grading sandbox runs Python 3.13 with the standard library only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (22, 22, 22)
NAVY = (16, 35, 63)
RED = (178, 34, 30)
GOLD = (201, 162, 39)
GREY = (90, 90, 86)
LIGHT_LINE = (190, 184, 172)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, text, color):
    f = font(SANS_B, 16)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + 22


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead -------------------------------------------------------
d.rectangle([0, 0, W, 112], fill=NAVY)
cx, cy, r = 60, 56, 29
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
d.ellipse([cx - 11, cy - r, cx + 11, cy + r], outline=GOLD, width=2)
d.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)
d.line([cx - r + 8, cy - 21, cx + r - 8, cy - 21], fill=GOLD, width=2)
d.line([cx - r + 8, cy + 21, cx + r - 8, cy + 21], fill=GOLD, width=2)
d.text((104, 20), "THE WORLD IN ONE DAY", font=font(SERIF, 50),
       fill=(255, 255, 255))
d.text((104, 78), "The day's world news, in one image",
       font=font(SERIF_REG, 19), fill=(205, 210, 220))

# ---- Date strip -----------------------------------------------------
d.rectangle([0, 112, W, 146], fill=RED)
d.text((28, 117), "SATURDAY, 28 NOVEMBER 2026",
       font=font(SANS_B, 23), fill=(255, 255, 255))
tag = "ALL THE NEWS THAT MATTERED"
d.text((W - 28 - d.textlength(tag, font=font(SANS_B, 17)), 121),
       tag, font=font(SANS_B, 17), fill=(255, 230, 220))

# ---- Lead story: Kunar school blast ---------------------------------
LX, LY, LW, LH = 28, 160, 968, 240
d.rectangle([LX, LY, LX + LW, LY + LH], outline=INK, width=3)
d.rectangle([LX, LY, LX + LW, LY + 7], fill=RED)
kicker(d, LX + 20, LY + 18, "Kunar, Afghanistan  —  Lead story", RED)
yy = para(d, LX + 20, LY + 44, "Kunar school blast kills 7, "
        "injures 99", font(SERIF, 40), INK, 570, 46)
para(d, LX + 20, yy + 8,
     "An explosion at a mining explosives depot next to a middle "
     "school in Asadabad killed seven students on Saturday morning, "
     "officials said.",
     font(SANS, 20), INK, 570, 26)

# Lead illustration: valley school at dusk, smoke rising
ix, iy, iw, ih = LX + 622, LY + 18, 326, 204
d.rectangle([ix, iy, ix + iw, iy + ih], fill=(58, 74, 96))
d.rectangle([ix, iy, ix + iw, iy + 56], fill=(232, 150, 80))
d.ellipse([ix + 238, iy + 10, ix + 286, iy + 58], fill=(250, 214, 130))
d.polygon([(ix, iy + ih), (ix + 90, iy + 92), (ix + 170, iy + ih)],
          fill=(40, 52, 70))
d.polygon([(ix + 110, iy + ih), (ix + 220, iy + 78), (ix + iw, iy + ih)],
          fill=(30, 40, 56))
d.rectangle([ix + 60, iy + 142, ix + 180, iy + ih], fill=(236, 228, 210))
d.polygon([(ix + 50, iy + 142), (ix + 120, iy + 112),
           (ix + 190, iy + 142)], fill=(178, 34, 30))
d.rectangle([ix + 108, iy + 168, ix + 132, iy + ih], fill=(90, 60, 40))
for wx in (72, 148):
    d.rectangle([ix + wx, iy + 152, ix + wx + 22, iy + 170],
                fill=(250, 214, 130))
for (sx, sy, sr) in [(238, 124, 15), (252, 104, 19), (234, 82, 22),
                     (254, 62, 17)]:
    d.ellipse([ix + sx - sr, iy + sy - sr, ix + sx + sr, iy + sy + sr],
              fill=(200, 200, 196))
d.text((ix + 8, iy + 8), "ASADABAD, KUNAR",
       font=font(SANS_B, 14), fill=(40, 30, 20))

# ---- Story grid -----------------------------------------------------
def card(x, y, w, h, tag, color, headline, body, head_size=26):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=color)
    kicker(d, x + 15, y + 14, tag, color)
    yy = para(d, x + 15, y + 40, headline, font(SERIF, head_size),
              INK, w - 30, head_size + 5)
    para(d, x + 15, yy + 5, body, font(SANS, 17), (40, 40, 40),
         w - 30, 22)


GY = 414
card(28, GY, 474, 176, "Melbourne, Australia", (0, 90, 60),
     "Landslide ends 12 years of Labor in Victoria",
     "The Coalition swept the state poll. Jess Wilson, 36, becomes "
     "Victoria's first elected female premier; Ben Carroll lost his seat.")
card(522, GY, 474, 176, "Taipei, Taiwan", (0, 70, 130),
     "Taiwan votes as China sends 33 warplanes",
     "Voters chose mayors in 22 cities and counties and voted on "
     "nuclear power. The KMT kept Taipei; the DPP won 9 of 22 races.")
card(28, GY + 188, 474, 176, "Middle East", RED,
     "Missile at Riyadh downed; 2 MSF staff killed in Gaza",
     "Saudi defences downed a Houthi missile aimed at Riyadh. An "
     "Israeli strike killed two MSF watchmen at a Gaza City clinic — "
     "its 17th staff killed there.")
card(522, GY + 188, 474, 176, "Ukraine war", (110, 60, 120),
     "Russia claims record drone night; Kyiv offers sea truce",
     "Moscow said it downed 1,246 Ukrainian drones overnight — "
     "unverified. Kyiv proposed a Black Sea ceasefire for food exports.")
card(28, GY + 376, 968, 138, "Mombasa, Kenya", (150, 90, 0),
     "Cult leader guilty over 123 followers starved to death",
     "A court convicted Paul Mackenzie of manslaughter for the deaths "
     "of 123 followers of his Shakahola church, who he told to fast "
     "to death. He is already serving 200 years for murdering 191 people.",
     head_size=25)

# ---- Footer ---------------------------------------------------------
FY = 946
d.line([28, FY, W - 28, FY], fill=LIGHT_LINE, width=2)
para(d, 28, FY + 10,
     "Also reported today: Germany passes a record €556bn budget for "
     "2027  •  Uganda begins Africa's first trial of an mRNA Ebola "
     "vaccine  •  Spain votes in a snap general election on Sunday.",
     font(SANS, 16), GREY, 968, 21)
d.text((28, 1000), "Sources: Reuters, AP, AFP — reported 28 November 2026",
       font=font(SANS, 14), fill=GREY)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")
