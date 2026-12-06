#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news picture (1024x1024 PNG).

Deterministic: no network, no clock, no randomness. Every scene is drawn
by hand with Pillow primitives -- no downloaded pictures or screenshots.
The news was researched on 5-6 December 2026 from Reuters, AP, BBC, CNN,
the Wall Street Journal, UKMTO and others; see NEWS-RESEARCH-20261205.md
for the sourcing. Run: python3 render.py (writes entry.png next to this file)
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/noto"

PAPER = (244, 239, 228)
INK = (24, 24, 24)
NAVY = (18, 32, 56)
NAVY2 = (26, 48, 84)
GOLD = (201, 162, 39)
CREAM = (244, 239, 228)
RED = (178, 34, 34)
GREY = (96, 92, 84)
CARD = (255, 253, 247)
RULE = (24, 24, 24)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("NotoSerif-Black.ttf", 46)
F_KICK = font("NotoSans-Bold.ttf", 14)
F_LEAD_H = font("NotoSerif-Bold.ttf", 27)
F_H = font("NotoSerif-Bold.ttf", 20)
F_BODY = font("NotoSans-Regular.ttf", 14)
F_BODY_B = font("NotoSans-Bold.ttf", 14)
F_ALSO = font("NotoSans-Regular.ttf", 13)
F_ALSO_B = font("NotoSans-Bold.ttf", 13)
F_FOOT = font("NotoSans-Regular.ttf", 12)
F_FOOT_B = font("NotoSans-Bold.ttf", 12)
F_NUM = font("NotoSerif-Black.ttf", 30)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit in `max_w` px."""
    lines, cur = [], ""
    for word in text.split():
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


def para(draw, x, y, text, fnt, max_w, fill, leading=None):
    """Draw a wrapped paragraph; return the y just below its last line."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(draw, x, y, w, h, fill=CARD, outline=(198, 190, 174)):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=1)


def sky_band(d, x, y, w, h, top, bottom):
    """Vertical gradient sky."""
    for i in range(h):
        t = i / max(h - 1, 1)
        col = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=col)


# ---------------------------------------------------------------- scenes

def scene_fort_hood(d, x, y, w, h):
    """Dawn over the Fort Hood gate: flag at half-mast, quiet parade ground."""
    sky_band(d, x, y, w, h, (232, 196, 150), (148, 168, 196))
    # low sun glow
    d.ellipse([x + w - 130, y + h - 120, x + w - 30, y + h - 20],
              fill=(240, 214, 160))
    # distant hills
    d.polygon([(x, y + h - 70), (x + 120, y + h - 108), (x + 260, y + h - 76),
               (x + w, y + h - 96), (x + w, y + h - 60), (x, y + h - 60)],
              fill=(96, 104, 122))
    # parade ground
    d.rectangle([x, y + h - 60, x + w, y + h], fill=(120, 112, 92))
    d.rectangle([x, y + h - 60, x + w, y + h - 54], fill=(150, 142, 122))
    # gate pillars and sign
    d.rectangle([x + 28, y + h - 128, x + 52, y + h - 60], fill=(52, 52, 52))
    d.rectangle([x + w - 52, y + h - 128, x + w - 28, y + h - 60],
                fill=(52, 52, 52))
    d.rectangle([x + 28, y + h - 150, x + w - 28, y + h - 128],
                fill=(52, 52, 52))
    d.text((x + w // 2, y + h - 147), "FORT HOOD",
           font=font("NotoSans-Bold.ttf", 15), fill=(244, 239, 228),
           anchor="ma")
    # flagpole, flag at half-mast
    d.rectangle([x + w - 92, y + 18, x + w - 88, y + h - 60], fill=(40, 40, 40))
    d.polygon([(x + w - 88, y + 44), (x + w - 40, y + 52),
               (x + w - 88, y + 60)], fill=(178, 34, 34))
    d.rectangle([x + w - 88, y + 44, x + w - 70, y + 60], fill=(30, 58, 95))
    # three still figures (silhouettes) standing at rest
    for fx in (x + 90, x + 130, x + 170):
        d.ellipse([fx - 5, y + h - 96, fx + 5, y + h - 86], fill=(30, 30, 30))
        d.rectangle([fx - 6, y + h - 86, fx + 6, y + h - 60], fill=(30, 30, 30))


def scene_reko_diq(d, x, y, w, h):
    """Balochistan mountains at night: the mine camp, floodlights, helicopter."""
    sky_band(d, x, y, w, h, (20, 24, 44), (58, 62, 96))
    d.ellipse([x + w - 70, y + 12, x + w - 34, y + 48], fill=(226, 220, 200))
    # mountain ridges (kept inside the scene box)
    d.polygon([(x, y + h - 52), (x + 90, y + 18), (x + 200, y + h - 44),
               (x + 320, y + 12), (x + w, y + h - 40), (x + w, y + h - 52),
               (x, y + h - 52)], fill=(44, 40, 52))
    d.polygon([(x, y + h - 30), (x + 140, y + 34), (x + 300, y + h - 44),
               (x + w, y + h - 28), (x + w, y + h - 30), (x, y + h - 30)],
              fill=(64, 56, 48))
    # ground
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(96, 80, 60))
    # camp buildings with lit windows
    for bx, bw, bh in ((x + 30, 70, 26), (x + 120, 54, 20), (x + 190, 80, 24)):
        d.rectangle([bx, y + h - 30 - bh, bx + bw, y + h - 30],
                    fill=(30, 28, 34))
        for wx in range(bx + 8, bx + bw - 6, 16):
            d.rectangle([wx, y + h - 30 - bh + 6, wx + 7, y + h - 30 - bh + 14],
                        fill=(240, 200, 90))
    # floodlight poles
    for px in (x + 300, x + 400):
        d.rectangle([px, y + h - 78, px + 3, y + h - 30], fill=(24, 24, 24))
        d.ellipse([px - 8, y + h - 86, px + 12, y + h - 66],
                  fill=(250, 230, 140))
    # helicopter silhouette with searchlight beam
    hx, hy = x + w - 150, y + 22
    d.ellipse([hx, hy, hx + 64, hy + 16], fill=(16, 16, 20))
    d.rectangle([hx + 56, hy + 4, hx + 96, hy + 10], fill=(16, 16, 20))
    d.rectangle([hx + 18, hy - 8, hx + 46, hy - 4], fill=(16, 16, 20))
    d.polygon([(hx + 8, hy + 16), (hx + 30, hy + 16), (hx + 70, y + h - 30),
               (hx + 20, y + h - 30)], fill=(250, 230, 140))


def scene_tankers(d, x, y, w, h):
    """Dawn at sea off Fujairah: a tanker ablaze, black smoke, a second ship."""
    sky_band(d, x, y, w, h, (238, 200, 150), (180, 190, 205))
    d.ellipse([x + 40, y + 16, x + 96, y + 72], fill=(244, 220, 170))
    # sea
    d.rectangle([x, y + h - 36, x + w, y + h], fill=(44, 74, 102))
    for wy in (y + h - 28, y + h - 14):
        for wx in range(x + 8, x + w - 20, 46):
            d.line([(wx, wy), (wx + 26, wy)], fill=(120, 150, 178), width=2)
    # tanker hull and deck
    d.rectangle([x + 60, y + h - 72, x + w - 120, y + h - 36],
                fill=(104, 32, 28))
    d.rectangle([x + 60, y + h - 80, x + w - 120, y + h - 72],
                fill=(150, 140, 120))
    d.rectangle([x + w - 200, y + h - 104, x + w - 150, y + h - 72],
                fill=(200, 196, 186))
    # flames on deck (kept inside the scene box)
    for fx, fh in ((x + 150, 26), (x + 200, 34), (x + 250, 24), (x + 300, 30)):
        d.polygon([(fx - 16, y + h - 80), (fx, y + h - 80 - fh),
                   (fx + 16, y + h - 80)], fill=(240, 120, 20))
        d.polygon([(fx - 8, y + h - 80), (fx, y + h - 80 - fh + 14),
                   (fx + 8, y + h - 80)], fill=(250, 200, 60))
    # smoke columns
    for sx in (x + 170, x + 240, x + 310):
        d.ellipse([sx - 26, y + 6, sx + 6, y + 44], fill=(40, 40, 44))
        d.ellipse([sx - 14, y + 26, sx + 18, y + 62], fill=(60, 60, 66))
        d.ellipse([sx - 22, y + 48, sx + 10, y + 84], fill=(80, 80, 86))
    # distant second ship
    d.rectangle([x + w - 90, y + h - 62, x + w - 30, y + h - 46],
                fill=(60, 66, 76))


def scene_f16(d, x, y, w, h):
    """A fighter over the Strait: blue sky, jet banking, drone boat below."""
    sky_band(d, x, y, w, h, (120, 168, 214), (214, 230, 240))
    for cx, cy, r in ((x + 60, y + 26, 26), (x + 90, y + 34, 20),
                      (x + 380, y + 20, 22)):
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                  fill=(240, 244, 248))
    # sea
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 96, 132))
    for wy in (y + h - 24, y + h - 12):
        for wx in range(x + 10, x + w - 20, 52):
            d.line([(wx, wy), (wx + 30, wy)], fill=(140, 175, 200), width=2)
    # jet silhouette, nose right, banking
    jx, jy = x + 150, y + 44
    d.polygon([(jx, jy + 10), (jx + 130, jy), (jx + 168, jy + 6),
               (jx + 130, jy + 12), (jx + 20, jy + 18)],
              fill=(40, 44, 52))
    d.polygon([(jx + 62, jy + 2), (jx + 96, jy - 26), (jx + 108, jy + 2)],
              fill=(40, 44, 52))
    d.polygon([(jx + 128, jy + 2), (jx + 142, jy - 14), (jx + 148, jy + 4)],
              fill=(40, 44, 52))
    # afterburner at the tail (left end)
    d.polygon([(jx, jy + 10), (jx - 22, jy + 14), (jx, jy + 18)],
              fill=(240, 120, 30))
    # drone boat on the water
    bx, by = x + w - 170, y + h - 30
    d.polygon([(bx, by), (bx + 90, by), (bx + 78, by - 12), (bx + 12, by - 12)],
              fill=(226, 226, 220))
    d.rectangle([bx + 40, by - 26, bx + 46, by - 12], fill=(60, 60, 64))
    d.ellipse([bx + 34, by - 32, bx + 52, by - 26], fill=(60, 60, 64))


def scene_space(d, x, y, w, h):
    """A satellite in orbit fires on a missile rising from Earth."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    # stars
    for sx, sy in ((x + 20, y + 14), (x + 60, y + 30), (x + 120, y + 10),
                   (x + 180, y + 26), (x + 250, y + 12), (x + 310, y + 34),
                   (x + 360, y + 16), (x + 420, y + 28), (x + 90, y + 44),
                   (x + 280, y + 44)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 225, 240))
    # Earth curve at the bottom (fully inside the scene box)
    d.ellipse([x, y + h - 30, x + w, y + h + 120],
              fill=(52, 96, 150))
    d.ellipse([x + 20, y + h - 22, x + w - 20, y + h + 100],
              fill=(38, 78, 128))
    # missile rising from Earth (left)
    mx, my = x + 90, y + h - 44
    d.polygon([(mx, my - 22), (mx + 7, my - 8), (mx + 7, my + 6),
               (mx, my + 10), (mx - 7, my + 6), (mx - 7, my - 8)],
              fill=(200, 200, 205))
    d.polygon([(mx - 7, my + 6), (mx, my + 18), (mx + 7, my + 6)],
              fill=(240, 140, 40))
    # satellite (top right) with solar panels
    sx, sy = x + w - 150, y + 18
    d.rectangle([sx, sy, sx + 56, sy + 24], fill=(180, 184, 192))
    d.rectangle([sx - 52, sy + 6, sx, sy + 18], fill=(40, 90, 180))
    d.rectangle([sx + 56, sy + 6, sx + 108, sy + 18], fill=(40, 90, 180))
    d.rectangle([sx + 20, sy - 8, sx + 36, sy], fill=(120, 124, 132))
    # beam from satellite to the missile
    d.line([(sx + 10, sy + 24), (mx + 4, my - 20)], fill=(250, 180, 60),
           width=4)
    d.ellipse([mx - 6, my - 28, mx + 14, my - 12], fill=(250, 200, 90))


def scene_gaza(d, x, y, w, h):
    """Rain over flooded tent camps: grey sky, tents half in water."""
    sky_band(d, x, y, w, h, (150, 162, 176), (196, 200, 204))
    # rain streaks
    for rx in range(x + 10, x + w - 6, 22):
        d.line([(rx, y + 8), (rx - 6, y + 30)], fill=(120, 132, 148), width=2)
        d.line([(rx + 8, y + 44), (rx + 2, y + 64)], fill=(120, 132, 148),
               width=2)
    # floodwater
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(90, 110, 128))
    for wy in (y + h - 26, y + h - 14):
        for wx in range(x + 8, x + w - 20, 40):
            d.line([(wx, wy), (wx + 24, wy)], fill=(150, 175, 195), width=2)
    # tents, half-submerged
    for tx, tc in ((x + 18, (210, 190, 150)), (x + 96, (180, 170, 140)),
                   (x + 176, (210, 190, 150))):
        d.polygon([(tx, y + h - 34), (tx + 34, y + h - 78),
                   (tx + 68, y + h - 34)], fill=tc)
        d.polygon([(tx + 28, y + h - 56), (tx + 40, y + h - 56),
                   (tx + 40, y + h - 34), (tx + 28, y + h - 34)],
                  fill=(70, 60, 50))
        d.line([(tx, y + h - 34), (tx + 68, y + h - 34)],
               fill=(70, 60, 50), width=2)


# ---------------------------------------------------------------- build

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    def draw_scene(scene_fn, x, y, w, h):
        """Render a scene onto its own tile and paste it, so no scene can
        ever paint outside its box."""
        tile = Image.new("RGB", (w, h))
        td = ImageDraw.Draw(tile)
        scene_fn(td, 0, 0, w, h)
        img.paste(tile, (x, y))

    # header band
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 104, W, 108], fill=GOLD)
    d.text((16, 14), "THE WORLD IN ONE PICTURE  \u00b7  MAKE.FUN NEWS IMAGE",
           font=F_KICK, fill=(201, 162, 39))
    d.text((16, 36), "SATURDAY 5 DECEMBER 2026", font=F_TITLE, fill=CREAM)
    d.text((1008, 20), "ONE DAY.\nONE PICTURE.", font=F_KICK,
           fill=(160, 180, 205), anchor="ra")

    # ---- lead: Fort Hood (full width)
    lx, ly, lw, lh = 16, 116, 992, 200
    card(d, lx, ly, lw, lh)
    draw_scene(scene_fort_hood, lx + 1, ly + 1, 400, lh - 2)
    d.line([(lx + 402, ly + 10), (lx + 402, ly + lh - 10)], fill=RULE, width=1)
    tx = lx + 420
    d.text((tx, ly + 12), "LEAD  \u00b7  UNITED STATES", font=F_KICK, fill=RED)
    d.text((tx, ly + 34), "Firing squad at Fort Hood", font=F_LEAD_H, fill=INK)
    para(d, tx, ly + 70,
         "Nidal Hasan, who killed 13 people in 2009, was executed by a "
         "14-soldier firing squad \u2014 the first US military execution "
         "since 1961, and the first by firing squad since the Second World "
         "War. He was pronounced dead at 1:17 p.m. in Texas, less than an "
         "hour after the Supreme Court refused a last emergency plea.",
         F_BODY, 992 - 420 - 16, INK)
    d.text((tx, ly + lh - 24), "55 survivors and family members watched.",
           font=F_BODY_B, fill=GREY)

    # ---- grid rows
    gw, gh = 492, 222
    gy1, gy2 = 324, 554
    cards = [
        (16, gy1, "PAKISTAN", "Siege at the copper mine",
         "Gunmen stormed Barrick\u2019s Reko Diq mine and took hostages. "
         "Eight hostages were killed \u2014 one Australian, two South "
         "Africans, five Pakistanis \u2014 before troops killed all seven "
         "attackers.",
         scene_reko_diq),
        (516, gy1, "STRAIT OF HORMUZ", "Tankers burn off Fujairah",
         "Four tanker incidents in 36 hours off the UAE coast, UKMTO "
         "confirmed; a projectile strike at dawn set one ablaze. Iran\u2019s "
         "claim that five tankers were ablaze in the Strait is unverified.",
         scene_tankers),
        (16, gy2, "STRAIT OF HORMUZ", "The jet that fell \u2014 who fired?",
         "The US now says its F-16, down near the Strait, may have been "
         "shot down by another American fighter. Iran claims the same; "
         "the cause is still under investigation.",
         scene_f16),
        (516, gy2, "SPACE WARFARE", "China fired a weapon from orbit",
         "US Adm. Samuel Paparo said on Saturday that China has tested a "
         "weapon fired from an orbiting satellite \u2014 \u201clifting the "
         "veil on space warfare\u201d. The test tried to hit a missile "
         "launched from Earth.",
         scene_space),
    ]
    for cx, cy, kick, head, body, scene in cards:
        card(d, cx, cy, gw, gh)
        draw_scene(scene, cx + 1, cy + 1, gw - 2, 108)
        ty = cy + 118
        d.text((cx + 14, ty), kick, font=F_KICK, fill=RED)
        d.text((cx + 14, ty + 18), head, font=F_H, fill=INK)
        para(d, cx + 14, ty + 44, body, F_BODY, gw - 28, INK, leading=18)

    # ---- wide strip: Gaza flooding
    gx, gy, gw2, gh2 = 16, 784, 992, 112
    card(d, gx, gy, gw2, gh2)
    draw_scene(scene_gaza, gx + 1, gy + 1, 268, gh2 - 2)
    d.line([(gx + 270, gy + 10), (gx + 270, gy + gh2 - 10)], fill=RULE, width=1)
    tx = gx + 286
    d.text((tx, gy + 10), "GAZA", font=F_KICK, fill=RED)
    d.text((tx, gy + 30), "Gaza\u2019s tents under water", font=F_LEAD_H, fill=INK)
    para(d, tx, gy + 66,
         "Gaza authorities say a third storm flooded 11,130 more tents "
         "\u2014 103,000 since November, 220,000 people affected. About "
         "1.4 million people now live in tents.",
         F_BODY, gw2 - 286 - 16, INK)

    # ---- ALSO strip
    ay, ah = 904, 66
    also = [
        ("RIYADH", "Houthi missile fired at the Saudi capital for a third "
         "night; the coalition says it was intercepted. A Red Sea port pier "
         "was hit."),
        ("SPORT", "Georgia beat Texas 34\u201317 for a third straight SEC "
         "title; Wake Forest upset Miami 34\u201331; Boston beat Detroit "
         "117\u2013103 in the NBA Cup."),
        ("BEIRUT", "Hezbollah\u2019s Qassem declared an open-ended \u201ccampaign "
         "to defend our existence\u201d as protests entered a fifth day; "
         "80+ security staff hurt."),
    ]
    for i, (kick, text) in enumerate(also):
        ax = 16 + i * 336
        if i:
            d.line([(ax - 8, ay + 6), (ax - 8, ay + ah - 6)],
                   fill=(198, 190, 174), width=1)
        d.text((ax, ay), "ALSO  \u00b7  " + kick, font=F_ALSO_B, fill=RED)
        para(d, ax, ay + 18, text, F_ALSO, 320, INK, leading=16)

    # ---- footer
    d.line([(16, 978), (1008, 978)], fill=RULE, width=1)
    d.text((16, 986),
           "Also: Malaysia & Singapore sign Johor Strait pact  \u00b7  MI6: Russia has "
           "suffered 1.6m casualties in Ukraine  \u00b7  Chess rest day \u2014 Sindarov "
           "leads Gukesh 5\u00bd\u20133\u00bd",
           font=F_FOOT, fill=GREY)
    d.text((16, 1002),
           "Reported Saturday 5 December 2026  \u2014  Sources: Reuters, AP, BBC, CNN, "
           "Wall Street Journal, UKMTO, Gaza authorities, Chess.com, Bernama",
           font=F_FOOT_B, fill=INK)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
