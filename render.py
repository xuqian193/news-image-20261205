#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news picture (1024x1024 PNG).

Deterministic: no network, no clock, no randomness. Every scene is drawn
by hand with Pillow primitives -- no downloaded pictures or screenshots.
The news was researched on 5-6 December 2026 from Reuters, AP, BBC, CNN,
the Wall Street Journal, UKMTO and others; see NEWS-RESEARCH-20261205.md
for the sourcing. Run: python3 render.py (writes entry.png next to this file)
"""
import math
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
F_LEAD_H = font("NotoSerif-Bold.ttf", 30)
F_H = font("NotoSerif-Bold.ttf", 22)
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


def wrap_mixed(draw, text, fnt, bold_fnt, bold_words, max_w):
    """Greedy word wrap where words in `bold_words` are measured (and
    drawn) in `bold_fnt`; returns lines of (word, is_bold) pairs."""
    lines, cur, cur_w = [], [], 0
    space_w = draw.textlength(" ", font=fnt)
    for word in text.split():
        bold = word in bold_words
        ww = draw.textlength(word, font=bold_fnt if bold else fnt)
        add = ww + (space_w if cur else 0)
        if cur and cur_w + add > max_w:
            lines.append(cur)
            cur, cur_w = [(word, bold)], ww
        else:
            cur.append((word, bold))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def para_mixed(draw, x, y, text, fnt, bold_fnt, bold_words, max_w, fill,
               leading=None):
    """Draw a wrapped paragraph with selected words in bold; return the y
    just below its last line. Line breaks match wrap_mixed exactly."""
    if leading is None:
        leading = int(fnt.size * 1.32)
    space_w = draw.textlength(" ", font=fnt)
    for line in wrap_mixed(draw, text, fnt, bold_fnt, bold_words, max_w):
        cx = x
        for word, bold in line:
            wf = bold_fnt if bold else fnt
            draw.text((cx, y), word, font=wf, fill=fill)
            cx += draw.textlength(word, font=wf) + space_w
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
    """Dawn over the Fort Hood gate: flag at full staff, firing squad at rest."""
    sky_band(d, x, y, w, h, (232, 196, 150), (148, 168, 196))
    # low sun: a full disc in the open sky above the gate beam (the old
    # half-disc sat behind the beam/hills and read as cut in half)
    d.ellipse([x + w - 140, y + 4, x + w - 100, y + 44],
              fill=(240, 214, 160))
    # distant hills
    d.polygon([(x, y + h - 70), (x + 120, y + h - 108), (x + 260, y + h - 76),
               (x + w, y + h - 96), (x + w, y + h - 60), (x, y + h - 60)],
              fill=(96, 104, 122))
    # tree line at the horizon, kept to the edges so the squad stays clear
    for tx, tr in ((x + 14, 8), (x + 34, 6), (x + 52, 7), (x + w - 58, 7),
                   (x + w - 36, 9), (x + w - 16, 6)):
        d.ellipse([tx - tr, y + h - 66 - tr, tx + tr, y + h - 60],
                  fill=(70, 82, 62))
    # parade ground
    d.rectangle([x, y + h - 60, x + w, y + h], fill=(120, 112, 92))
    d.rectangle([x, y + h - 60, x + w, y + h - 54], fill=(150, 142, 122))
    # a third drill line and grass tufts so the lower ground is not a flat
    # empty brown band
    d.line([(x + 12, y + h - 48), (x + w - 12, y + h - 48)],
           fill=(185, 180, 165), width=2)
    for gx, gy in ((x + 30, y + h - 44), (x + 62, y + h - 26),
                   (x + 150, y + h - 40), (x + 350, y + h - 28),
                   (x + 385, y + h - 44), (x + 210, y + h - 12),
                   (x + 260, y + h - 46)):
        d.line([(gx, gy), (gx, gy - 5)], fill=(88, 96, 70), width=2)
        d.line([(gx + 3, gy), (gx + 5, gy - 4)], fill=(88, 96, 70), width=2)
    # gate pillars and sign
    d.rectangle([x + 28, y + h - 128, x + 52, y + h - 60], fill=(52, 52, 52))
    d.rectangle([x + w - 52, y + h - 128, x + w - 28, y + h - 60],
                fill=(52, 52, 52))
    d.rectangle([x + 28, y + h - 150, x + w - 28, y + h - 128],
                fill=(52, 52, 52))
    d.text((x + w // 2, y + h - 147), "FORT HOOD",
           font=font("NotoSans-Bold.ttf", 15), fill=(244, 239, 228),
           anchor="ma")
    # flagpole (light grey so it reads against the dark gate beam) and a
    # simplified Stars and Stripes at full staff: no source in the
    # research notes records a half-mast order, so the flag flies at the
    # top of the pole (y+20..y+42) rather than inventing one.
    d.rectangle([x + w - 92, y + 18, x + w - 88, y + h - 60],
                fill=(110, 110, 110))
    fx0, fy0 = x + w - 88, y + 20
    d.rectangle([fx0, fy0, fx0 + 48, fy0 + 22], fill=(244, 244, 244))
    for i in (0, 2, 4, 6):
        d.rectangle([fx0, fy0 + i * 22 // 7, fx0 + 48,
                     fy0 + (i + 1) * 22 // 7], fill=(178, 34, 34))
    d.rectangle([fx0, fy0, fx0 + 20, fy0 + 12], fill=(30, 58, 95))
    for sx, sy in ((fx0 + 5, fy0 + 4), (fx0 + 13, fy0 + 4), (fx0 + 9, fy0 + 8)):
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(244, 244, 244))
    # firing squad: five soldiers in a line, heads, torsos, legs and rifles;
    # each gets a cap brim, a belt line and a rifle butt so they read as
    # soldiers, not chess pawns, plus a ground shadow under the boots
    for j, fx in enumerate((x + 80, x + 130, x + 180, x + 230, x + 280)):
        d.ellipse([fx - 5, y + h - 96, fx + 5, y + h - 86],
                  fill=(30, 30, 30))
        d.rectangle([fx - 5, y + h - 98, fx + 5, y + h - 94],
                    fill=(30, 30, 30))
        d.line([(fx + 2, y + h - 95), (fx + 9, y + h - 95)],
               fill=(30, 30, 30), width=2)
        d.rectangle([fx - 6, y + h - 86, fx + 6, y + h - 68],
                    fill=(30, 30, 30))
        d.line([(fx - 6, y + h - 76), (fx + 6, y + h - 76)],
               fill=(96, 96, 96), width=1)
        d.rectangle([fx - 5, y + h - 68, fx - 1, y + h - 60],
                    fill=(30, 30, 30))
        d.rectangle([fx + 1, y + h - 68, fx + 5, y + h - 60],
                    fill=(30, 30, 30))
        d.ellipse([fx - 8, y + h - 60, fx + 8, y + h - 57],
                  fill=(96, 90, 72))
        if j < 4:
            # rifle sloped across the chest, with a butt at the lower end
            d.line([(fx + 5, y + h - 84), (fx - 9, y + h - 66)],
                   fill=(18, 18, 18), width=3)
            d.line([(fx - 9, y + h - 66), (fx - 12, y + h - 61)],
                   fill=(18, 18, 18), width=4)
    # the rightmost soldier aims: rifle held horizontal at shoulder height,
    # with a stock at the rear so it reads as a rifle, not a stick
    fx = x + 280
    d.rectangle([fx - 8, y + h - 85, fx - 3, y + h - 79],
                fill=(18, 18, 18))
    d.line([(fx - 4, y + h - 82), (fx + 24, y + h - 82)],
           fill=(18, 18, 18), width=3)
    d.line([(fx + 20, y + h - 82), (fx + 20, y + h - 76)],
           fill=(18, 18, 18), width=2)
    # the officer in charge: a sixth, taller figure standing apart by the
    # flagpole, no rifle -- the 14th man of the 14-soldier squad (4 live
    # rounds, 9 blanks, 1 officer)
    ox = x + 330
    d.ellipse([ox - 5, y + h - 104, ox + 5, y + h - 94],
              fill=(30, 30, 30))
    d.rectangle([ox - 5, y + h - 106, ox + 5, y + h - 102],
                fill=(30, 30, 30))
    d.line([(ox - 5, y + h - 103), (ox + 5, y + h - 103)],
           fill=(200, 200, 200), width=1)
    d.rectangle([ox - 6, y + h - 94, ox + 6, y + h - 72],
                fill=(30, 30, 30))
    d.line([(ox - 6, y + h - 82), (ox + 6, y + h - 82)],
           fill=(96, 96, 96), width=1)
    d.rectangle([ox - 5, y + h - 72, ox - 1, y + h - 60],
                fill=(30, 30, 30))
    d.rectangle([ox + 1, y + h - 72, ox + 5, y + h - 60],
                fill=(30, 30, 30))
    d.ellipse([ox - 8, y + h - 60, ox + 8, y + h - 57],
              fill=(96, 90, 72))


def scene_reko_diq(d, x, y, w, h):
    """Balochistan mountains at night: the mine camp, floodlights, helicopter."""
    sky_band(d, x, y, w, h, (20, 24, 44), (58, 62, 96))
    # moon, in the sky gap between the two ridge peaks -- well clear of
    # the helicopter on the right
    d.ellipse([x + 176, y + 8, x + 208, y + 40], fill=(226, 220, 200))
    # stars fill the empty left sky
    for sx, sy in ((x + 90, y + 14), (x + 150, y + 10), (x + 230, y + 14),
                   (x + 300, y + 12), (x + 120, y + 34), (x + 250, y + 32)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 225, 240))
    # mountain ridges (kept inside the scene box; bottom edges zigzag so
    # they never read as a flat lake line)
    d.polygon([(x, y + h - 52), (x + 90, y + 18), (x + 200, y + h - 44),
               (x + 320, y + 12), (x + w, y + h - 40), (x + w, y + h - 48),
               (x + 300, y + h - 44), (x + 150, y + h - 54),
               (x, y + h - 48)], fill=(44, 40, 52))
    d.polygon([(x, y + h - 30), (x + 140, y + 34), (x + 300, y + h - 44),
               (x + w, y + h - 28), (x + w, y + h - 22),
               (x + 360, y + h - 26), (x + 220, y + h - 20),
               (x + 80, y + h - 26), (x, y + h - 24)],
              fill=(64, 56, 48))
    # ground
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(96, 80, 60))
    # camp buildings with pitched roofs, doors and lit windows
    for bx, bw, bh in ((x + 30, 70, 26), (x + 120, 54, 20), (x + 190, 80, 24)):
        top = y + h - 30 - bh
        d.polygon([(bx - 2, top), (bx + bw // 2, top - 8), (bx + bw + 2, top)],
                  fill=(16, 14, 18))
        d.rectangle([bx, top, bx + bw, y + h - 30], fill=(30, 28, 34))
        dx0 = bx + bw // 2 - 4
        d.rectangle([dx0, y + h - 42, dx0 + 8, y + h - 30],
                    fill=(52, 44, 36))
        for wx in range(bx + 8, bx + bw - 6, 16):
            if wx + 7 > dx0 and wx < dx0 + 8:
                continue
            d.rectangle([wx, top + 6, wx + 7, top + 14],
                        fill=(240, 200, 90))
    # floodlight poles, both clear of the helicopter and its beam; the
    # lamps are small bright dots on poles, not second moons
    for px in (x + 280, x + 452):
        d.rectangle([px, y + h - 78, px + 3, y + h - 30], fill=(24, 24, 24))
        d.ellipse([px - 6, y + h - 82, px + 6, y + h - 70],
                  fill=(250, 230, 140))
    # helicopter: flat body, cockpit window, thin tail boom with a fin, a
    # long rotor on a mast, and landing skids -- it must read as a
    # helicopter, not a submarine
    hx, hy = x + w - 150, y + 22
    # rotor on a wide mast with a hub, so it no longer floats above the body
    d.rectangle([hx + 26, hy - 1, hx + 34, hy + 4], fill=(16, 16, 20))
    d.ellipse([hx + 25, hy - 7, hx + 35, hy - 1], fill=(16, 16, 20))
    d.rectangle([hx - 8, hy - 5, hx + 72, hy - 1], fill=(16, 16, 20))
    d.ellipse([hx, hy + 4, hx + 62, hy + 16], fill=(16, 16, 20))
    # a pale top edge so the black body reads against the night sky
    d.line([(hx + 2, hy + 5), (hx + 60, hy + 5)], fill=(96, 106, 128),
           width=2)
    d.rectangle([hx + 6, hy + 7, hx + 16, hy + 12], fill=(120, 160, 200))
    d.rectangle([hx + 20, hy + 8, hx + 28, hy + 12], fill=(140, 170, 205))
    d.rectangle([hx + 58, hy + 8, hx + 96, hy + 13], fill=(16, 16, 20))
    d.polygon([(hx + 88, hy + 8), (hx + 94, hy - 2), (hx + 98, hy + 8)],
              fill=(16, 16, 20))
    d.line([(hx + 12, hy + 16), (hx + 12, hy + 21)], fill=(16, 16, 20),
           width=2)
    d.line([(hx + 48, hy + 16), (hx + 48, hy + 21)], fill=(16, 16, 20),
           width=2)
    d.line([(hx + 6, hy + 21), (hx + 56, hy + 21)], fill=(16, 16, 20),
           width=2)
    d.polygon([(hx + 8, hy + 16), (hx + 30, hy + 16), (hx + 70, y + h - 30),
               (hx + 20, y + h - 30)], fill=(250, 230, 140))


def scene_reko_mine_day(d, x, y, w, h):
    """Daytime open-pit copper mine: terraced benches, a haul road with
    trucks, and the breached gate -- the mine the night scene never shows.
    Now the Pakistan card's scene in entry.png; the night scene
    (scene_reko_diq) is kept as a backup."""
    sky_band(d, x, y, w, h, (168, 198, 224), (226, 228, 226))
    # a few small clouds
    for cx, cy, r in ((x + 60, y + 14, 18), (x + 84, y + 18, 13),
                      (x + 400, y + 10, 16)):
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                  fill=(244, 246, 248))
    # a small helicopter silhouette in the sky -- the military response
    # the night scene signalled with its floodlit helicopter, kept small
    # so the mine stays the subject
    hx, hy = x + 288, y + 10
    d.line([(hx - 2, hy), (hx + 48, hy)], fill=(56, 60, 70), width=2)
    d.rectangle([hx + 20, hy + 1, hx + 24, hy + 4], fill=(56, 60, 70))
    d.ellipse([hx + 4, hy + 4, hx + 34, hy + 12], fill=(56, 60, 70))
    d.rectangle([hx + 32, hy + 6, hx + 46, hy + 9], fill=(56, 60, 70))
    d.polygon([(hx + 44, hy + 6), (hx + 48, hy - 1), (hx + 50, hy + 6)],
              fill=(56, 60, 70))
    d.rectangle([hx + 8, hy + 6, hx + 14, hy + 9], fill=(148, 168, 188))
    d.line([(hx + 10, hy + 13), (hx + 28, hy + 13)], fill=(56, 60, 70),
           width=1)
    # terraced pit benches, top to bottom; each bench gets a darker
    # riser band under its top edge so the flat stripes read as steps
    # with a vertical face, not plowed field rows
    benches = (((150, 122, 78), 34, 48), ((132, 106, 66), 48, 62),
               ((114, 90, 56), 62, 78), ((94, 72, 46), 78, 100))
    for col, y0, y1 in benches:
        d.rectangle([x, y + y0, x + w, y + y1], fill=col)
        d.rectangle([x, y + y0, x + w, y + y0 + 4],
                    fill=tuple(max(0, c - 32) for c in col))
        d.line([(x, y + y0), (x + w, y + y0)], fill=(200, 170, 120),
               width=1)
    # pit floor: the bottom of the bowl, darker still
    d.rectangle([x, y + 94, x + w, y + h], fill=(70, 54, 36))
    # haul road cutting diagonally across the benches
    d.polygon([(x + 150, y + h), (x + 210, y + h), (x + 330, y + 34),
               (x + 300, y + 34)], fill=(188, 158, 118))
    d.line([(x + 150, y + h), (x + 300, y + 34)], fill=(220, 196, 150),
           width=1)
    # haul trucks on the road (yellow, with cabs and wheels)
    for tx, ty, s in ((x + 200, y + 80, 1.0), (x + 258, y + 54, 0.8)):
        bw, bh = int(26 * s), int(10 * s)
        d.rectangle([tx, ty, tx + bw, ty + bh], fill=(220, 180, 60))
        d.rectangle([tx + bw, ty + int(2 * s), tx + bw + int(8 * s),
                     ty + bh], fill=(200, 160, 50))
        for wx in (tx + 5, tx + bw - 5):
            d.ellipse([wx, ty + bh - 2, wx + int(6 * s), ty + bh + 2],
                      fill=(30, 30, 30))
    # dust puffs behind the lower truck
    for dx, dy, dr in ((x + 188, y + 86, 5), (x + 178, y + 82, 4),
                       (x + 196, y + 90, 4)):
        d.ellipse([dx - dr, dy - dr, dx + dr, dy + dr],
                  fill=(210, 190, 160))
    # the breached gate, bottom right, made large enough to read at 2x:
    # two tall leaning posts, the fallen panel, scattered debris and dust
    # still hanging over the breach -- the frame gave way, not just a door
    d.line([(x + 388, y + h), (x + 376, y + h - 36)], fill=(38, 34, 28),
           width=4)
    d.line([(x + 456, y + h), (x + 464, y + h - 32)], fill=(38, 34, 28),
           width=4)
    # a broken fence run sags in from the left of the gate
    d.line([(x + 352, y + h - 6), (x + 376, y + h - 14)],
           fill=(52, 46, 38), width=2)
    d.line([(x + 352, y + h), (x + 348, y + h - 18)], fill=(52, 46, 38),
           width=3)
    # fallen panel: a large grey-brown slab lying at a steep angle,
    # its top edge clear of the posts so it reads as torn off
    d.polygon([(x + 382, y + h - 26), (x + 452, y + h - 16),
               (x + 456, y + h - 4), (x + 388, y + h - 8)],
              fill=(112, 102, 90))
    d.line([(x + 382, y + h - 26), (x + 452, y + h - 16)],
           fill=(70, 62, 52), width=2)
    for sx in (404, 424, 444):
        d.line([(x + sx, y + h - 22), (x + sx, y + h - 8)],
               fill=(88, 80, 70), width=1)
    # debris chunks scattered around the panel
    for dx, dy, dw, dh in ((x + 368, y + h - 6, 8, 4),
                           (x + 460, y + h - 8, 7, 4),
                           (x + 420, y + h - 3, 9, 3),
                           (x + 396, y + h - 2, 6, 3)):
        d.rectangle([dx, dy, dx + dw, dy + dh], fill=(64, 56, 46))
    # dust still hanging over the breach: only two low puffs, flattened
    # and sitting on the panel's top edge -- the big floating circles
    # above the panel read as soap bubbles (audit 4, P1-2)
    d.ellipse([x + 402 - 7, y + h - 31, x + 402 + 7, y + h - 23],
              fill=(208, 192, 168))
    d.ellipse([x + 436 - 6, y + h - 26, x + 436 + 6, y + h - 19],
              fill=(208, 192, 168))
    # a small excavator on the top bench, big enough to read at 2x:
    # tracks on the bench's top edge, body and cab against the sky,
    # boom up with a bucket -- the old 18x8 box was a stray dark patch
    d.rectangle([x + 112, y + 22, x + 142, y + 34], fill=(70, 60, 50))
    d.rectangle([x + 116, y + 15, x + 128, y + 22], fill=(70, 60, 50))
    d.rectangle([x + 110, y + 34, x + 144, y + 38], fill=(46, 40, 34))
    d.line([(x + 140, y + 26), (x + 162, y + 14)], fill=(70, 60, 50),
           width=3)
    d.rectangle([x + 160, y + 14, x + 168, y + 20], fill=(70, 60, 50))


def scene_tankers(d, x, y, w, h):
    """Dawn at sea off Fujairah: a tanker ablaze, one smoke column, a second ship."""
    sky_band(d, x, y, w, h, (238, 200, 150), (180, 190, 205))
    d.ellipse([x + 40, y + 16, x + 96, y + 72], fill=(244, 220, 170))
    # sea: long gentle swells, not dashed lane markings
    d.rectangle([x, y + h - 36, x + w, y + h], fill=(44, 74, 102))
    for wy, ph in ((y + h - 30, 0.0), (y + h - 20, 1.2), (y + h - 8, 2.4)):
        pts = [(x + i * 14, wy + int(2 * math.sin(i * 0.9 + ph)))
               for i in range(36)]
        d.line(pts, fill=(120, 150, 178), width=2, joint="curve")
    # tanker hull with a slanted bow, and deck
    d.polygon([(x + 60, y + h - 72), (x + w - 120, y + h - 72),
               (x + w - 132, y + h - 36), (x + 60, y + h - 36)],
              fill=(104, 32, 28))
    d.rectangle([x + 60, y + h - 80, x + w - 120, y + h - 72],
                fill=(150, 140, 120))
    for vx, vw in ((x + 90, 10), (x + 130, 8)):
        d.rectangle([vx, y + h - 78, vx + vw, y + h - 72],
                    fill=(120, 110, 95))
    # bridge block, clear of the smoke
    d.rectangle([x + w - 200, y + h - 96, x + w - 150, y + h - 72],
                fill=(200, 196, 186))
    for wx in (x + w - 194, x + w - 180, x + w - 166):
        d.rectangle([wx, y + h - 90, wx + 8, y + h - 84],
                    fill=(60, 60, 64))
    # ONE smoke column: a wide, leaning, ragged-edged plume in mid-grey
    # (not a narrow solid-black shape), rising from the deck fire, drawn
    # before the flames so the fire stays visible
    d.polygon([(x + 208, y + h - 72), (x + 204, y + h - 78),
               (x + 212, y + h - 84), (x + 206, y + h - 90),
               (x + 216, y + h - 94), (x + 226, y + h - 96),
               (x + 236, y + h - 92), (x + 244, y + h - 88),
               (x + 240, y + h - 82), (x + 250, y + h - 76),
               (x + 246, y + h - 72)], fill=(56, 56, 60))
    d.polygon([(x + 218, y + h - 72), (x + 214, y + h - 78),
               (x + 220, y + h - 84), (x + 216, y + h - 89),
               (x + 224, y + h - 92), (x + 232, y + h - 89),
               (x + 228, y + h - 83), (x + 236, y + h - 77),
               (x + 232, y + h - 72)], fill=(88, 88, 92))
    # a detached wisp drifting off the top of the column, pale and small
    # so it reads as smoke, not a rock
    d.polygon([(x + 248, y + h - 90), (x + 254, y + h - 95),
               (x + 260, y + h - 93), (x + 258, y + h - 88),
               (x + 252, y + h - 87)], fill=(132, 132, 137))
    # big flames on deck, in front of the smoke; tips stay inside the frame
    for fx, tip in ((x + 150, 4), (x + 205, 2), (x + 260, 6)):
        d.polygon([(fx - 18, y + h - 72), (fx - 9, tip + 8), (fx, tip),
                   (fx + 9, tip + 8), (fx + 18, y + h - 72)],
                  fill=(240, 120, 20))
        d.polygon([(fx - 9, y + h - 72), (fx - 4, tip + 10), (fx, tip + 6),
                   (fx + 4, tip + 10), (fx + 9, y + h - 72)],
                  fill=(250, 200, 60))
    # firelight reflected on the water under the burning ship
    for rx in range(x + 140, x + 280, 24):
        d.line([(rx, y + h - 30), (rx + 14, y + h - 30)],
               fill=(240, 140, 40), width=2)
    for rx in range(x + 152, x + 280, 28):
        d.line([(rx, y + h - 22), (rx + 10, y + h - 22)],
               fill=(250, 180, 80), width=2)
    # distant second ship, hull bottom exactly on the waterline
    d.rectangle([x + 8, y + h - 46, x + 58, y + h - 36], fill=(60, 66, 76))
    d.rectangle([x + 30, y + h - 52, x + 44, y + h - 46], fill=(80, 86, 96))
    d.line([(x + 37, y + h - 58), (x + 37, y + h - 52)],
           fill=(80, 86, 96), width=2)


def scene_f16(d, x, y, w, h):
    """A fighter going down over the Strait: diving jet with a smoke trail,
    drone boat below."""
    sky_band(d, x, y, w, h, (120, 168, 214), (214, 230, 240))
    # both clouds are two overlapping ellipses now, drawn the same way;
    # the left one sits low, clear of the jet's smoke trail
    for cx, cy, r in ((x + 70, y + 48, 20), (x + 100, y + 54, 15),
                      (x + 372, y + 18, 20), (x + 398, y + 26, 15)):
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
                  fill=(240, 244, 248))
    # sea: short choppy wave crests, not dashed lane markings
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 96, 132))
    for wy, off in ((y + h - 26, 0), (y + h - 16, 18), (y + h - 7, 8)):
        for wx in range(x + 10 + off, x + w - 24, 36):
            d.arc([wx, wy, wx + 16, wy + 6], 180, 360,
                  fill=(140, 175, 200), width=2)
    # a distant ship on the horizon, so the sea is not empty behind the jet
    d.rectangle([x + 28, y + h - 38, x + 58, y + h - 34],
                fill=(70, 90, 110))
    d.line([(x + 43, y + h - 46), (x + 43, y + h - 38)],
           fill=(70, 90, 110), width=2)
    # the jet is going down, not cruising: nose dropped, a smoke trail
    # streaming from the tail, no afterburner. The main wing is a darker
    # shade than the fuselage so the two no longer merge into one dart.
    # smoke trail: one continuous tapered band streaming from the tail,
    # lighter toward the far end so it thins and fades -- the four
    # discrete circles read as a dotted line of bubbles (audit 4, P1-4)
    jx, jy = x + 130, y + 26
    d.polygon([(jx - 4, jy), (jx - 78, jy - 13), (jx - 82, jy - 6),
               (jx - 4, jy + 8)], fill=(140, 140, 145))
    d.polygon([(jx - 40, jy - 5), (jx - 78, jy - 13), (jx - 82, jy - 6),
               (jx - 40, jy + 1)], fill=(168, 168, 173))
    d.line([(jx - 6, jy + 4), (jx + 8, jy + 6)], fill=(130, 130, 135),
           width=4)
    d.polygon([(jx + 8, jy), (jx + 168, jy + 24), (jx + 172, jy + 28),
               (jx + 162, jy + 34), (jx + 16, jy + 14)],
              fill=(40, 44, 52))
    d.polygon([(jx + 66, jy + 8), (jx + 114, jy + 12), (jx + 136, jy + 34),
               (jx + 88, jy + 22)], fill=(28, 32, 40))
    # small vertical tail at the rear only
    d.polygon([(jx + 10, jy), (jx + 20, jy - 18), (jx + 28, jy + 2)],
              fill=(40, 44, 52))
    # canopy glint near the nose, so it reads as a jet, not a dart
    d.polygon([(jx + 130, jy + 18), (jx + 148, jy + 22), (jx + 146, jy + 26),
               (jx + 130, jy + 22)], fill=(120, 160, 200))
    # drone boat on the water: pointed bow, hull sitting in the waterline,
    # low cabin, thin mast with a radar dome, foam wake behind it
    bx, by = x + w - 190, y + h - 34
    d.polygon([(bx, by + 8), (bx + 110, by + 8), (bx + 96, by - 6),
               (bx + 14, by - 6)], fill=(226, 226, 220))
    # a soft shadow under the hull, in the water -- not the hard dark
    # stripe across the hull that read as a rope from the jet to the boat
    d.line([(bx - 4, by + 8), (bx + 114, by + 8)], fill=(40, 80, 110),
           width=2)
    d.rectangle([bx + 45, by - 18, bx + 62, by - 6], fill=(200, 200, 194))
    d.line([(bx + 53, by - 30), (bx + 53, by - 18)], fill=(60, 60, 64),
           width=2)
    # radar dome: smaller and pale grey, not a black lollipop on the mast
    d.ellipse([bx + 50, by - 34, bx + 56, by - 28], fill=(150, 150, 155))
    for wx in range(bx - 52, bx - 6, 14):
        d.line([(wx, by + 6), (wx + 8, by + 6)], fill=(220, 235, 240),
               width=2)
    d.arc([bx + 96, by - 2, bx + 118, by + 8], 270, 90,
          fill=(220, 235, 240), width=2)


def scene_space(d, x, y, w, h):
    """A satellite in orbit fires on a missile rising from Earth."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    # stars (kept off the beam's path)
    for sx, sy in ((x + 20, y + 14), (x + 60, y + 30), (x + 120, y + 10),
                   (x + 180, y + 26), (x + 250, y + 12), (x + 310, y + 34),
                   (x + 360, y + 16), (x + 452, y + 40), (x + 90, y + 44),
                   (x + 280, y + 44)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 225, 240))
    # Earth: a single curve at the bottom, with a thin atmosphere arc
    d.ellipse([x, y + h - 30, x + w, y + h + 120],
              fill=(52, 96, 150))
    d.arc([x - 6, y + h - 36, x + w + 6, y + h + 126], 180, 360,
          fill=(120, 180, 220), width=2)
    # cloud wisps on the Earth disc: three overlapping blobs in varied
    # blues, not one clean-edged oval that reads as a stuck-on patch
    d.ellipse([x + 292, y + h - 20, x + 318, y + h - 14],
              fill=(140, 180, 210))
    d.ellipse([x + 310, y + h - 16, x + 342, y + h - 10],
              fill=(160, 195, 220))
    d.ellipse([x + 330, y + h - 20, x + 352, y + h - 15],
              fill=(130, 170, 200))
    # missile rising from Earth, nose up: red-tipped nose cone, white body,
    # fins at the base, exhaust flame below pointing down at the Earth
    mx = x + 110
    d.polygon([(mx - 7, y + 62), (mx, y + 50), (mx + 7, y + 62)],
              fill=(200, 200, 205))
    d.polygon([(mx - 3, y + 58), (mx, y + 50), (mx + 3, y + 58)],
              fill=(200, 60, 40))
    d.rectangle([mx - 7, y + 62, mx + 7, y + 84], fill=(210, 212, 216))
    d.line([(mx - 7, y + 62), (mx - 7, y + 84)], fill=(120, 120, 125),
           width=1)
    d.line([(mx + 7, y + 62), (mx + 7, y + 84)], fill=(120, 120, 125),
           width=1)
    d.ellipse([mx - 2, y + 68, mx + 2, y + 72], fill=(40, 90, 160))
    d.polygon([(mx - 7, y + 84), (mx - 7, y + 72), (mx - 17, y + 86)],
              fill=(180, 50, 40))
    d.polygon([(mx + 7, y + 84), (mx + 7, y + 72), (mx + 17, y + 86)],
              fill=(180, 50, 40))
    d.polygon([(mx - 5, y + 84), (mx, y + 98), (mx + 5, y + 84)],
              fill=(240, 140, 40))
    d.polygon([(mx - 3, y + 84), (mx, y + 94), (mx + 3, y + 84)],
              fill=(250, 210, 80))
    # satellite above the missile: body, blue solar panels with panel lines,
    # antenna mast and dish -- readable as a satellite at a glance
    sx, sy = x + 150, y + 14
    d.rectangle([sx - 52, sy + 6, sx, sy + 18], fill=(40, 90, 180))
    d.rectangle([sx + 56, sy + 6, sx + 108, sy + 18], fill=(40, 90, 180))
    for px in (sx - 40, sx - 28, sx - 16, sx + 68, sx + 80, sx + 92):
        d.line([(px, sy + 6), (px, sy + 18)], fill=(20, 60, 140), width=1)
    d.rectangle([sx, sy, sx + 56, sy + 24], fill=(180, 184, 192))
    d.rectangle([sx, sy, sx + 8, sy + 24], fill=(200, 160, 60))
    d.rectangle([sx + 18, sy - 8, sx + 22, sy], fill=(120, 124, 132))
    d.ellipse([sx + 12, sy - 12, sx + 28, sy - 6], fill=(120, 124, 132))
    # small second satellite far right, for balance
    d.rectangle([x + 400, y + 16, x + 420, y + 26], fill=(160, 164, 172))
    d.rectangle([x + 384, y + 20, x + 400, y + 24], fill=(40, 90, 180))
    d.rectangle([x + 420, y + 20, x + 436, y + 24], fill=(40, 90, 180))
    # beam: from the satellite's lower corner steeply down to the missile's
    # body -- 45 px across, 48 px down, about 47 degrees off horizontal
    # (measured from the drawn endpoints; a pixel fit of the thick line
    # reads 37-41 deg because the impact flash biases it)
    d.line([(sx + 5, sy + 24), (mx, y + 72)], fill=(250, 180, 60), width=5)
    d.line([(sx + 5, sy + 24), (mx, y + 72)], fill=(255, 220, 120), width=2)
    # impact flash where the beam strikes the missile
    d.ellipse([mx - 7, y + 65, mx + 7, y + 79], fill=(250, 200, 90))
    d.ellipse([mx - 4, y + 68, mx + 4, y + 76], fill=(255, 240, 180))


def scene_gaza(d, x, y, w, h):
    """Rain over flooded tent camps: tents half-submerged in floodwater."""
    sky_band(d, x, y, w, h, (150, 162, 176), (196, 200, 204))
    # rain streaks
    for rx in range(x + 10, x + w - 6, 22):
        d.line([(rx, y + 8), (rx - 6, y + 30)], fill=(120, 132, 148), width=2)
        d.line([(rx + 8, y + 44), (rx + 2, y + 64)], fill=(120, 132, 148),
               width=2)
    # tents, drawn first so the water can cover their lower halves; the
    # middle tent leans, its apex off-centre
    tents = ((x + 18, (210, 190, 150), 78, 0),
             (x + 96, (180, 170, 140), 70, -6),
             (x + 176, (210, 190, 150), 82, 0))
    for tx, tc, apex, lean in tents:
        d.polygon([(tx, y + h - 34), (tx + 34 + lean, y + h - apex),
                   (tx + 68, y + h - 34)], fill=tc)
    # guy ropes from each apex staked out to the waterline: a diagonal
    # line out from the peak is what makes a triangle read as a tent,
    # not a sail. Drawn before the water so only the above-water part
    # shows, ending exactly at the waterline.
    for tx, tc, apex, lean in tents:
        rope = tuple(c - 70 for c in tc)
        d.line([(tx + 34 + lean, y + h - apex), (tx - 8, y + h - 56)],
               fill=rope, width=1)
        d.line([(tx + 34 + lean, y + h - apex), (tx + 76, y + h - 56)],
               fill=rope, width=1)
    # floodwater: the waterline cuts every tent across its middle
    d.rectangle([x, y + h - 56, x + w, y + h], fill=(90, 110, 128))
    # NO trapezoid reflections: triangle above the waterline + a
    # hull-shaped trapezoid below it composed a sailboat (audit 4).
    # With the reflections gone the scene reads as tent peaks rising
    # out of floodwater; the guy ropes carry the tent reading.
    # ripples where the waterline crosses each tent
    for tx, tc, apex, lean in tents:
        d.arc([tx - 8, y + h - 62, tx + 76, y + h - 50], 180, 360,
              fill=(170, 195, 210), width=2)
        d.arc([tx + 6, y + h - 60, tx + 62, y + h - 52], 180, 360,
              fill=(150, 175, 195), width=1)
    # water surface: long wavy lines and scattered foam dots
    for wy, ph in ((y + h - 40, 0.0), (y + h - 26, 1.4), (y + h - 12, 2.6)):
        pts = [(x + i * 12, wy + int(2 * math.sin(i * 0.8 + ph)))
               for i in range(23)]
        d.line(pts, fill=(150, 175, 195), width=2, joint="curve")
    for dx, dy in ((x + 30, y + h - 34), (x + 130, y + h - 20),
                   (x + 220, y + h - 32), (x + 70, y + h - 8),
                   (x + 180, y + h - 6)):
        d.ellipse([dx, dy, dx + 3, dy + 3], fill=(170, 195, 210))
    # small dark doorways on the tent faces, just above the waterline
    for tx, tc, apex, lean in tents:
        d.rectangle([tx + 30, y + h - 64, tx + 38, y + h - 56],
                    fill=(70, 60, 50))


def scene_mi6(d, x, y, w, h):
    """MI6 chief at the Doha Forum: speaker at a lectern, Ukraine map screen."""
    sky_band(d, x, y, w, h, (16, 28, 52), (40, 60, 96))
    # stage floor
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(28, 30, 36))
    # spotlight cone behind the speaker
    d.polygon([(x + 70, y), (x + 150, y), (x + 180, y + h - 8),
               (x + 40, y + h - 8)], fill=(64, 84, 120))
    # forum banner
    d.text((x + 16, y + 8), "DOHA FORUM", font=font("NotoSans-Bold.ttf", 13),
           fill=(201, 162, 39))
    # speaker silhouette at the lectern, with a white shirt front
    d.ellipse([x + 101, y + 38, x + 119, y + 56], fill=(24, 24, 28))
    d.polygon([(x + 88, y + h - 8), (x + 92, y + 60), (x + 128, y + 60),
               (x + 132, y + h - 8)], fill=(24, 24, 28))
    d.polygon([(x + 106, y + 60), (x + 114, y + 60), (x + 110, y + 72)],
              fill=(220, 220, 220))
    # lectern and microphone
    d.polygon([(x + 78, y + h - 8), (x + 142, y + h - 8), (x + 134, y + 70),
               (x + 86, y + 70)], fill=(70, 50, 36))
    d.rectangle([x + 82, y + 66, x + 138, y + 72], fill=(90, 64, 44))
    d.line([(x + 128, y + 70), (x + 136, y + 56)], fill=(20, 20, 20),
           width=2)
    d.ellipse([x + 133, y + 51, x + 139, y + 57], fill=(20, 20, 20))
    # big screen: Ukraine map outline with a label
    d.rectangle([x + 250, y + 10, x + 470, y + 88], fill=(20, 36, 64),
                outline=(201, 162, 39), width=2)
    d.polygon([(x + 272, y + 32), (x + 300, y + 20), (x + 340, y + 22),
               (x + 380, y + 20), (x + 420, y + 30), (x + 446, y + 42),
               (x + 428, y + 52), (x + 436, y + 60), (x + 398, y + 62),
               (x + 362, y + 58), (x + 344, y + 66), (x + 332, y + 58),
               (x + 300, y + 62), (x + 274, y + 52), (x + 264, y + 40)],
              fill=(90, 140, 200), outline=(201, 162, 39))
    d.ellipse([x + 427, y + 47, x + 433, y + 53], fill=(200, 60, 40))
    d.text((x + 360, y + 70), "UKRAINE", font=font("NotoSans-Bold.ttf", 11),
           fill=(201, 162, 39), anchor="ma")


def scene_strait(d, x, y, w, h):
    """Merged Strait card: the burning tanker, plus a small jet overhead."""
    scene_tankers(d, x, y, w, h)
    # small jet silhouette in the clear sky at top right
    d.line([(x + 330, y + 20), (x + 360, y + 16)], fill=(240, 244, 248),
           width=2)
    d.polygon([(x + 360, y + 16), (x + 420, y + 10), (x + 445, y + 14),
               (x + 420, y + 18), (x + 375, y + 20)], fill=(40, 44, 52))
    d.polygon([(x + 415, y + 12), (x + 425, y + 4), (x + 430, y + 12)],
              fill=(40, 44, 52))


# ---------------------------------------------------------------- build

def build(out_name="entry.png", grid_cards=None, footer_first=None):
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
    d.text((tx, ly + 12), "LEAD  \u00b7  UNITED STATES  \u00b7  5 DEC", font=F_KICK, fill=RED)
    d.text((tx, ly + 34), "Firing squad at Fort Hood", font=F_LEAD_H, fill=INK)
    para_mixed(d, tx, ly + 70,
         "Nidal Hasan, who killed 13 people in 2009, was executed by a "
         "14-soldier firing squad \u2014 the first US military execution "
         "since 1961, and the first by firing squad since World War II. "
         "He was pronounced dead at 1:17 p.m. CST at Fort Hood, less than an "
         "hour after the Supreme Court rejected his second emergency request. "
         "Four soldiers fired live rounds; nine fired blanks; one officer was "
         "in charge.",
         F_BODY, F_BODY_B, {"14-soldier"}, 992 - 420 - 16, INK)
    d.text((tx, ly + lh - 30), "55 victims and family members watched.",
           font=F_BODY_B, fill=GREY)

    # ---- grid rows (scene 100 tall: 3-line bodies end 14 px above the
    # card bottom, matching the 14 px side margins)
    gw, gh = 492, 222
    gy1, gy2 = 324, 554
    cards = grid_cards if grid_cards is not None else [
        (16, gy1, "PAKISTAN \u00b7 5 DEC", "Siege at the copper-gold mine",
         "BLF gunmen stormed the Reko Diq copper-gold mine and took "
         "hostages. Nine were killed \u2014 one Australian, two South "
         "Africans, five Pakistanis and a soldier \u2014 before troops "
         "killed the seven attackers.",
         scene_reko_mine_day, {"Nine"}),
        (516, gy1, "GULF OF OMAN \u00b7 5 DEC", "Tanker hit off Fujairah",
         "UKMTO confirmed four tanker incidents in 36 hours off the UAE; "
         "a morning projectile strike set one ablaze \u2014 fire out, its crew "
         "safe. Iran\u2019s claim that five tankers were ablaze in the "
         "Strait is unverified.",
         scene_tankers, {"four"}),
        (16, gy2, "STRAIT OF HORMUZ \u00b7 5 DEC", "The jet that fell \u2014 who fired?",
         "The US now says its F-16 near the Strait may have been shot down "
         "by another American fighter jet. Iran blames another US F-16 "
         "outright; the cause is still under investigation.",
         scene_f16, None),
        (516, gy2, "SPACE WARFARE \u00b7 5 DEC", "Paparo: China fired a weapon from orbit",
         "US Adm. Samuel Paparo said on Saturday that China tested a "
         "weapon fired from orbit \u2014 \u201cThe veil on space-based weapons has "
         "been removed.\u201d It tried to intercept a missile launched from Earth.",
         scene_space, None),
    ]
    for cx, cy, kick, head, body, scene, bold in cards:
        card(d, cx, cy, gw, gh)
        draw_scene(scene, cx + 1, cy + 1, gw - 2, 100)
        ty = cy + 110
        d.text((cx + 14, ty), kick, font=F_KICK, fill=RED)
        d.text((cx + 14, ty + 18), head, font=F_H, fill=INK)
        if bold:
            para_mixed(d, cx + 14, ty + 44, body, F_BODY, F_BODY_B, bold,
                       gw - 28, INK, leading=18)
        else:
            para(d, cx + 14, ty + 44, body, F_BODY, gw - 28, INK, leading=18)

    # ---- wide strip: Gaza flooding
    gx, gy, gw2, gh2 = 16, 784, 992, 112
    card(d, gx, gy, gw2, gh2)
    draw_scene(scene_gaza, gx + 1, gy + 1, 268, gh2 - 2)
    d.line([(gx + 270, gy + 10), (gx + 270, gy + gh2 - 10)], fill=RULE, width=1)
    tx = gx + 286
    d.text((tx, gy + 10), "GAZA \u00b7 5 DEC", font=F_KICK, fill=RED)
    d.text((tx, gy + 30), "Gaza\u2019s tents under water", font=F_LEAD_H, fill=INK)
    para_mixed(d, tx, gy + 66,
         "Gaza authorities say a third storm flooded 11,130 more tents "
         "\u2014 more than 103,000 tents since 7 November, more than 220,000 people "
         "affected \u2014 and about 1.4 million people now live in tents.",
         F_BODY, F_BODY_B, {"11,130"}, gw2 - 286 - 16, INK)

    # ---- ALSO strip
    ay, ah = 904, 66
    # hairline above ALSO: it previously floated on 8 px of white against
    # the Gaza card, and its last line sat 8 px above the footer rule
    d.line([(16, 900), (1008, 900)], fill=(198, 190, 174), width=1)
    also = [
        ("RIYADH", "Houthi missile fired at the Saudi capital for a third "
         "night; the coalition says it was intercepted. Houthis hit a Red "
         "Sea port pier."),
        ("SPORT", "Georgia beat Texas 34\u201317 for a third straight SEC "
         "title; Wake Forest upset Miami 34\u201331; Boston beat Detroit "
         "117\u2013103 in the NBA Cup."),
        ("BEIRUT", "Hezbollah\u2019s Qassem declared a \u201ccampaign "
         "to defend our existence\u201d as protests entered a fifth day; "
         "80+ soldiers and security personnel injured."),
    ]
    for i, (kick, text) in enumerate(also):
        ax = 16 + i * 336
        if i:
            d.line([(ax - 8, ay + 6), (ax - 8, ay + ah - 6)],
                   fill=(198, 190, 174), width=1)
        d.text((ax, ay), "ALSO  \u00b7  " + kick, font=F_ALSO_B, fill=RED)
        para(d, ax, ay + 18, text, F_ALSO, 320, INK, leading=15)

    # ---- footer
    d.line([(16, 978), (1008, 978)], fill=RULE, width=1)
    d.text((16, 986),
           footer_first if footer_first is not None else
           "In brief: Malaysia & Singapore sign supplementary Johor Strait pact  \u00b7  MI6: Russia\u2019s "
           "Ukraine casualties top 1.6 million  \u00b7  Chess rest day \u2014 Sindarov "
           "leads Gukesh 5.5\u20133.5",
           font=F_FOOT, fill=GREY)
    d.text((16, 1002),
           "Reported Saturday 5 December 2026  \u2014  Sources: Reuters, AP, BBC, CNN, "
           "WSJ, Al Jazeera, UKMTO, Gaza authorities, Chess.com, Bernama, FIDE, "
           "Singapore PMO, CNA",
           font=F_FOOT_B, fill=INK)

    img.save(os.path.join(HERE, out_name), optimize=True)
    print("wrote " + out_name)


def build_merge():
    """Variant: Tankers + F-16 merged into one Strait card; the freed grid
    slot goes to MI6 as a main card. MI6 leaves the footer ticker."""
    gw, gh = 492, 222
    gy1, gy2 = 324, 554
    merge_cards = [
        (16, gy1, "PAKISTAN \u00b7 5 DEC", "Siege at the copper-gold mine",
         "BLF gunmen stormed the Reko Diq copper-gold mine and took "
         "hostages. Nine were killed \u2014 one Australian, two South "
         "Africans, five Pakistanis and a soldier \u2014 before troops "
         "killed the seven attackers.",
         scene_reko_diq, {"Nine"}),
        (516, gy1, "STRAIT OF HORMUZ \u00b7 5 DEC", "Tanker hit, jet down",
         "Four tanker incidents in 36 hours off the UAE; a morning strike "
         "set one ablaze \u2014 fire out, crew safe. The US now says its "
         "F-16 may have been shot down by another American fighter; Iran "
         "agrees, cause still open.",
         scene_strait, None),
        (16, gy2, "DOHA FORUM \u00b7 5 DEC", "MI6: Russia\u2019s 1.6m casualties",
         "MI6 chief Blaise Metreweli said on Saturday at the Doha Forum "
         "that Russia has suffered more than 1.6 million casualties in "
         "Ukraine since 2022, including more than 600,000 killed.",
         scene_mi6, None),
        (516, gy2, "SPACE WARFARE \u00b7 5 DEC", "Paparo: China fired a weapon from orbit",
         "US Adm. Samuel Paparo said on Saturday that China tested a "
         "weapon fired from orbit \u2014 \u201cThe veil on space-based weapons has "
         "been removed.\u201d It tried to intercept a missile launched from Earth.",
         scene_space, None),
    ]
    build("entry-merge.png", merge_cards,
          "In brief: Malaysia & Singapore sign supplementary Johor Strait pact  \u00b7  Chess rest day "
          "\u2014 Sindarov leads Gukesh 5.5\u20133.5")


if __name__ == "__main__":
    build()
    build_merge()
