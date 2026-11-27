#!/usr/bin/env python3
"""Builds entry.png (1024x1024): the world news of Friday 27 November 2026 in one image.
Deterministic: fixed layout, fixed text, system fonts only, no network, no randomness.
Every text block is wrapped and line-capped to its budgeted box, so nothing overlaps.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 246, 236)
INK = (20, 32, 46)
NAVY = (27, 58, 85)
RED = (178, 34, 52)
WHITE = (255, 255, 255)
CARD = (255, 253, 247)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw, maxlines=None):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if maxlines and len(lines) > maxlines:
        lines = lines[:maxlines]
        last = lines[-1]
        while last and d.textlength(last + "…", font=font) > maxw:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
    return lines


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- header (0..104) + date strip (104..150) ----------
d.rectangle([0, 0, W, 104], fill=NAVY)
d.text((36, 16), "THE WORLD IN ONE DAY", font=f(FB, 38), fill=WHITE)
d.text((38, 64), "The day's biggest stories, at a glance", font=f(FD, 21), fill=(196, 214, 230))
d.rectangle([0, 104, W, 150], fill=RED)
d.text((36, 112), "FRIDAY  27  NOVEMBER  2026", font=f(FB, 29), fill=WHITE)
r_txt = "ONE DAY · ONE IMAGE · WORLD NEWS"
d.text((W - 36 - d.textlength(r_txt, font=f(FB, 20)), 117), r_txt, font=f(FB, 20), fill=(255, 214, 200))

# ---------- lead story (166..366) ----------
LY, LH = 166, 216
d.rounded_rectangle([28, LY, W - 28, LY + LH], radius=14, fill=CARD, outline=INK, width=3)
d.rectangle([28, LY, 44, LY + LH], fill=RED)
d.text((64, LY + 12), "LEAD  ·  WORLD — KUWAIT & THE STRAIT OF HORMUZ", font=f(FB, 20), fill=RED)
d.text((64, LY + 38), "Drone strike in Kuwait kills two Italians;", font=f(FB, 35), fill=INK)
d.text((64, LY + 79), "tankers hit mines off Hormuz", font=f(FB, 35), fill=INK)
sub = "Italy blames Iranian drones; Tehran denies any role. Two tankers struck naval mines in the strait, Iran's Guards say — and oil surges."
for i, line in enumerate(wrap(d, sub, f(FD, 20), W - 130, maxlines=2)):
    d.text((64, LY + 120 + i * 24), line, font=f(FD, 20), fill=(52, 64, 78))
chips = [("2", "Italians killed"), ("$96.57", "Brent crude, +8% in 3 days"), ("2", "tankers ablaze")]
cx = 64
for big, small in chips:
    bw = int(d.textlength(big, font=f(FB, 25))) + int(d.textlength("  " + small, font=f(FD, 18))) + 30
    d.rounded_rectangle([cx, LY + 176, cx + bw, LY + 210], radius=8, fill=(238, 231, 214))
    d.text((cx + 13, LY + 181), big, font=f(FB, 25), fill=RED)
    d.text((cx + 17 + d.textlength(big, font=f(FB, 25)), LY + 186), small, font=f(FD, 18), fill=INK)
    cx += bw + 16

# ---------- cards (grid 382.., 3 rows of 150 + 8 gap -> ends 848) ----------
cards = [
    ("POLITICS · EUROPE", (37, 99, 172),
     "EU summit ends early, deadlocked",
     "€45bn Ukraine loan put off to December."),
    ("WORLD · GAZA", (178, 34, 52),
     "Israeli strikes kill 10 in Gaza",
     "Five homes destroyed, dozens of families displaced."),
    ("HEALTH · CONGO", (16, 128, 96),
     "Ebola cases pass 12,000",
     "Outbreak grows as fighting disrupts aid deliveries."),
    ("SOCIETY · BRITAIN", (112, 74, 160),
     "UK net migration: 77,000",
     "Lowest since 1997, down from a 944,000 peak."),
    ("TECHNOLOGY · AI", (0, 119, 140),
     "Robot data lifts AI success",
     "10,807 robot tasks; success 0.8% to 21.2% tuned."),
    ("SCIENCE · SPACE", (66, 66, 150),
     "Closest supernova in 15 years",
     "A white dwarf's blast, caught early by astronomers."),
    ("ENVIRONMENT · PACIFIC", (24, 130, 60),
     "El Niño nears record strength",
     "Pacific +3.3°C vs normal: flood & drought risk."),
    ("SPORT · NFL", (196, 110, 20),
     "Thanksgiving NFL thrillers",
     "Bills edge Chiefs 13–10; Bears stun Lions 39–35."),
    ("CULTURE · EGYPT", (150, 108, 20),
     "Curse papyrus, 3,400 yrs old",
     "Ancient curse text found in a temple rubbish dump."),
]

GX, GY, CW, CH, GAP = 28, 394, 312, 148, 8
for i, (cat, color, head, body) in enumerate(cards):
    x = GX + (i % 3) * (CW + GAP)
    y = GY + (i // 3) * (CH + GAP)
    d.rounded_rectangle([x, y, x + CW, y + CH], radius=12, fill=CARD, outline=(205, 198, 180), width=2)
    d.rectangle([x, y, x + CW, y + 8], fill=color)
    d.text((x + 16, y + 14), cat, font=f(FB, 16), fill=color)
    hl = wrap(d, head, f(FB, 24), CW - 32, maxlines=2)
    for j, line in enumerate(hl):
        d.text((x + 16, y + 38 + j * 27), line, font=f(FB, 24), fill=INK)
    by = y + 38 + len(hl) * 27 + 4
    max_body = max(1, (y + CH - 8 - by) // 20)
    for j, line in enumerate(wrap(d, body, f(FD, 17), CW - 32, maxlines=int(max_body))):
        d.text((x + 16, by + j * 20), line, font=f(FD, 17), fill=(52, 64, 78))

# ---------- bottom ticker (864..1024) ----------
TY = 868
d.rectangle([0, TY, W, H], fill=INK)
d.text((36, TY + 14), "ALSO TODAY — 27 NOVEMBER", font=f(FB, 20), fill=(255, 196, 90))
briefs = [
    "Trump urges Putin to end military aggression across Europe",
    "North Korea pauses missile shipments to Russia, Kyiv's spies say",
    "Bangladesh garment workers clash with police over a 36% wage rise",
    "US storm batters Thanksgiving travel as partners reject new tariffs",
]
for i, b in enumerate(briefs):
    d.text((36, TY + 48 + i * 27), "•  " + b, font=f(FD, 20), fill=WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png")
