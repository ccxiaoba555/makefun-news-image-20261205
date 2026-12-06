#!/usr/bin/env python3
"""Compose the 5 December 2026 world-news front page (1024x1024) with PIL."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 24, 20)
MUTE = (96, 90, 80)
RULE = (40, 38, 34)
LEAD_BG = (238, 231, 216)
PANEL_RULE = (178, 168, 150)

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, maxw, leading):
    for ln in wrap(draw, text, font, maxw):
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 44  # margin
CW = W - 2 * M

# ---- masthead ----
d.line([(M, 30), (W - M, 30)], fill=RULE, width=3)
d.line([(M, 38), (W - M, 38)], fill=RULE, width=1)
f_mast = F(SERIF_B, 66)
title = "THE WORLD IN ONE DAY"
tw = d.textlength(title, font=f_mast)
d.text(((W - tw) / 2, 52), title, font=f_mast, fill=INK)
f_sub = F(SANS, 20)
sub = "The day's biggest stories, on one page"
sw = d.textlength(sub, font=f_sub)
d.text(((W - sw) / 2, 132), sub, font=f_sub, fill=MUTE)

# ---- date band ----
d.rectangle([0, 168, W, 224], fill=(30, 42, 66))
f_date = F(SERIF_B, 34)
date_txt = "Saturday, 5 December 2026"
dw = d.textlength(date_txt, font=f_date)
d.text((M, 179), date_txt, font=f_date, fill=(255, 255, 255))
f_ed = F(SANS, 19)
ed = "WORLD NEWS EDITION"
ew = d.textlength(ed, font=f_ed)
d.text((W - M - ew, 187), ed, font=f_ed, fill=(196, 205, 224))

# ---- lead story ----
LY = 244
d.rectangle([M, LY, W - M, LY + 218], fill=LEAD_BG)
d.rectangle([M, LY, M + 10, LY + 218], fill=(166, 38, 32))
LX = M + 34
f_kick = F(SANS_B, 19)
d.text((LX, LY + 16), "MIDDLE EAST  ·  TOP STORY", font=f_kick, fill=(166, 38, 32))
f_lead = F(SERIF_B, 41)
y = text_block(d, LX, LY + 44,
               "US F-16 crashes near Strait of Hormuz as Gulf tensions flare",
               f_lead, INK, CW - 58, 50)
f_body = F(SANS, 21)
text_block(d, LX, y + 8,
           "The pilot was rescued by a US drone boat off Oman. Saudi Arabia "
           "announced a military response to Houthi attacks, and Red Sea "
           "shipping faced renewed uncertainty.",
           f_body, (52, 48, 42), CW - 58, 29)

# ---- panels: 2 cols x 3 rows ----
panels = [
    ("CHINA · DISASTER", (178, 96, 20),
     "Tunnel truck fire kills 26 in Fujian",
     "A truck caught fire inside a highway tunnel in China's Fujian province, killing 26 people."),
    ("UKRAINE · WAR", (166, 38, 32),
     "Russian missile hits Kyiv shopping centre",
     "At least four people were killed and 12 wounded in the strike on a Kyiv shopping mall."),
    ("PAKISTAN · ATTACK", (30, 110, 76),
     "Separatists storm Reko Diq mine, take hostages",
     "Baloch gunmen killed nine people and seized hostages at the copper-gold mine in Balochistan."),
    ("UNITED STATES · JUSTICE", (30, 42, 66),
     "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, who shot 13 people dead in 2009, became the first US military execution since 1961."),
    ("SPACE · CHINA", (90, 52, 140),
     "Tianwen-2 samples a tiny asteroid",
     "China's probe collected its first samples from Kamo'oalewa, the smallest body ever sampled. They return to Earth in 2027."),
    ("GAMBIA · ELECTION", (190, 120, 10),
     "Gambians vote for president — with marbles",
     "1.1 million voters dropped marbles into candidate drums as President Barrow sought a third term."),
]

GY = LY + 218 + 26
col_w = (CW - 28) // 2
row_h = 148
f_pk = F(SANS_B, 16)
f_ph = F(SERIF_B, 25)
f_pb = F(SANS, 18)
for i, (kick, kc, head, body) in enumerate(panels):
    cx = M + (i % 2) * (col_w + 28)
    cy = GY + (i // 2) * row_h
    d.line([(cx, cy), (cx + col_w, cy)], fill=PANEL_RULE, width=2)
    d.text((cx, cy + 9), kick, font=f_pk, fill=kc)
    y = text_block(d, cx, cy + 34, head, f_ph, INK, col_w, 30)
    text_block(d, cx, y + 4, body, f_pb, (52, 48, 42), col_w, 23)

# ---- footer ----
FY = GY + 3 * row_h + 2
d.line([(M, FY), (W - M, FY)], fill=RULE, width=2)
f_foot = F(SANS, 16)
foot = "Sources: Reuters · Associated Press · Al Jazeera · SpaceNews · CNSA  —  compiled 6 December 2026"
fw = d.textlength(foot, font=f_foot)
d.text(((W - fw) / 2, FY + 12), foot, font=f_foot, fill=MUTE)

img.save("/home/hatch/workspace/makefun/news-image-20261205-work/entry.png", optimize=True)
print("saved")
