#!/usr/bin/env python3
"""Generate the newspaper front page for Sunday 6 December 2026.

Draws a 1024x1024 PNG with PIL: masthead 'The Sunday Globe', one lead
story (Gambia votes with glass marbles) in a tall left column, two
stacked stories on the right, three stories across the bottom. Every
card names its source and the date 6 December 2026.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 24, 22)
RED = (163, 22, 33)
GREY = (90, 84, 76)
RULE = (60, 55, 48)
CARD_BG = (255, 253, 247)
LEAD_BG = (255, 250, 238)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def source_line(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=RED)


def card_frame(x, y, w, h, bg=CARD_BG):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=bg,
                        outline=RULE, width=2)


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=RED)


# ---------------------------------------------------------------- masthead
d.text((W // 2, 16), "THE SUNDAY GLOBE", font=font(SERIF_B, 62),
       fill=INK, anchor="ma")
d.text((W // 2, 92), "Sunday, 6 December 2026  ·  World Edition  ·  One page, one day",
       font=font(SANS, 19), fill=GREY, anchor="ma")
d.line([24, 122, 1000, 122], fill=INK, width=3)
d.line([24, 127, 1000, 127], fill=INK, width=1)

# ---------------------------------------------------------------- lead scene
LX, LY, LW, LH = 24, 140, 540, 500
card_frame(LX, LY, LW, LH, bg=LEAD_BG)
# scene: warm Gambian sky, sun, three voting drums, falling marbles
SX, SY, SW, SH = LX + 2, LY + 2, LW - 4, 236
d.rectangle([SX, SY, SX + SW, SY + SH], fill=(250, 214, 140))
d.ellipse([SX + SW - 96, SY + 18, SX + SW - 36, SY + 78], fill=(235, 120, 40))
# distant baobab
d.rectangle([SX + 46, SY + 96, SX + 58, SY + SH - 60], fill=(120, 82, 40))
d.ellipse([SX + 8, SY + 62, SX + 96, SY + 118], fill=(86, 128, 66))
# ground
d.rectangle([SX, SY + SH - 60, SX + SW, SY + SH], fill=(196, 148, 92))
# three drums (green, yellow, red) with marble slots
drums = [(SX + 70, (34, 139, 80)), (SX + 235, (214, 164, 32)),
         (SX + 400, (178, 44, 44))]
for dx, col in drums:
    d.rectangle([dx, SY + 120, dx + 110, SY + SH - 8], fill=col,
                outline=(40, 30, 20), width=3)
    d.ellipse([dx - 4, SY + 108, dx + 114, SY + 132], fill=(240, 236, 220),
              outline=(40, 30, 20), width=3)
    d.ellipse([dx + 42, SY + 114, dx + 68, SY + 126], fill=(30, 30, 30))
# falling marbles (glass, coloured)
for mx, my, mc in [(SX + 120, SY + 60, (70, 130, 200)),
                   (SX + 150, SY + 40, (220, 60, 60)),
                   (SX + 285, SY + 52, (60, 180, 90)),
                   (SX + 455, SY + 44, (240, 200, 40))]:
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=mc,
              outline=(255, 255, 255), width=2)
    d.ellipse([mx - 5, my - 6, mx - 1, my - 2], fill=(255, 255, 255))
# a voter's arm reaching down, dropping a marble into the middle drum
d.line([SX + 350, SY + 2, SX + 296, SY + 92], fill=(150, 104, 70), width=20)
d.line([SX + 322, SY + 44, SX + 306, SY + 68], fill=(245, 242, 235), width=24)
d.ellipse([SX + 280, SY + 84, SX + 312, SY + 116], fill=(150, 104, 70))
d.ellipse([SX + 284, SY + 64, SX + 302, SY + 82], fill=(70, 130, 200),
          outline=(255, 255, 255), width=2)

ty = LY + 252
kicker(d, LX + 20, ty, "THE GAMBIA VOTES  ·  LEAD STORY")
ty += 26
ty = para(d, LX + 20, ty, "Marbles decide a presidency",
          font(SERIF_B, 40), LW - 40, 46)
ty += 6
ty = para(d, LX + 20, ty,
          "Gambians vote the old way — a glass marble dropped into a "
          "drum — as President Adama Barrow seeks a third term.",
          font(SANS, 20), LW - 40, 26)
assert ty <= LY + LH - 40, f"lead summary overflow: ends {ty}"
source_line(d, LX + 20, LY + LH - 34, "AP  ·  6 December 2026")

# ---------------------------------------------------------------- right column
RX, RW = 588, 412


def small_card(x, y, w, h, scene, kick, headline, summary, source):
    card_frame(x, y, w, h)
    scene(x + 2, y + 2, w - 4, 84)
    ty = y + 94
    kicker(d, x + 14, ty, kick)
    ty += 23
    ty = para(d, x + 14, ty, headline, font(SERIF_B, 23), w - 28, 27)
    ty += 4
    end = para(d, x + 14, ty, summary, font(SANS, 16), w - 28, 20)
    assert end <= y + h - 32, f"summary overflow in {kick}: ends {end}"
    source_line(d, x + 14, y + h - 28, source)


def scene_sea(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 200, 224))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(38, 90, 130))
    # parachute canopy over the sea, pilot below it
    d.pieslice([x + 26, y + 4, x + 74, y + 34], 180, 360, fill=(240, 120, 60))
    d.line([x + 30, y + 20, x + 48, y + 44], fill=(60, 60, 60), width=2)
    d.line([x + 70, y + 20, x + 52, y + 44], fill=(60, 60, 60), width=2)
    d.ellipse([x + 42, y + 44, x + 58, y + 60], fill=(240, 240, 240),
              outline=(60, 60, 60), width=2)
    # jet silhouette flying away
    d.polygon([(x + 150, y + 34), (x + 210, y + 26), (x + 200, y + 42),
               (x + 150, y + 46)], fill=(60, 64, 70))
    d.polygon([(x + 168, y + 30), (x + 186, y + 12), (x + 196, y + 30)],
              fill=(60, 64, 70))
    d.polygon([(x + 150, y + 40), (x + 132, y + 48), (x + 150, y + 48)],
              fill=(60, 64, 70))
    # drone boat
    d.polygon([(x + 250, y + h - 30), (x + 350, y + h - 30),
               (x + 338, y + h - 12), (x + 262, y + h - 12)],
              fill=(200, 60, 50))
    d.rectangle([x + 288, y + h - 44, x + 312, y + h - 30], fill=(240, 240, 240))


def scene_city_night(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 58))
    for sx, sy in [(x + 40, y + 14), (x + 120, y + 26), (x + 200, y + 10),
                   (x + 290, y + 22), (x + 330, y + 12)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 220))
    # skyline
    for bx, bw, bh in [(x + 10, 46, 34), (x + 66, 38, 52), (x + 114, 52, 44),
                       (x + 176, 40, 60), (x + 226, 48, 38),
                       (x + 284, 56, 50)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(12, 16, 34))
        for wy in range(y + h - bh + 6, y + h - 4, 12):
            d.rectangle([bx + 6, wy, bx + 12, wy + 6], fill=(255, 210, 90))
    # intercepted missile: bright streak + burst
    d.line([x + 90, y + 12, x + 250, y + 52], fill=(255, 200, 60), width=4)
    for r in range(10, 2, -3):
        d.ellipse([x + 250 - r, y + 52 - r, x + 250 + r, y + 52 + r],
                  fill=(255, 150, 40) if r > 5 else (255, 240, 180))


small_card(RX, 140, RW, 244, scene_sea, "STRAIT OF HORMUZ",
           "F-16 down; pilot rescued",
           "A US fighter jet crashed near the strait. Its pilot was "
           "pulled from the sea with help from an uncrewed drone boat.",
           "AP / AFP  ·  6 December 2026")
small_card(RX, 396, RW, 244, scene_city_night, "YEMEN  ·  SAUDI ARABIA",
           "Missile for Riyadh shot down",
           "The Saudi-led coalition intercepted a missile aimed at the "
           "Saudi capital, then struck a fuel facility in Sanaa.",
           "AP  ·  6 December 2026")

# ---------------------------------------------------------------- bottom row
BY, BH, BW = 664, 320, 312


def scene_flag(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 232))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 130, 110))
    # flagpole + US flag at half-mast, base gate
    d.rectangle([x + 40, y + 10, x + 46, y + h - 26], fill=(70, 70, 70))
    for i, col in enumerate([(178, 44, 44), (255, 255, 255)] * 4):
        d.rectangle([x + 46, y + 14 + i * 6, x + 150, y + 20 + i * 6], fill=col)
    d.rectangle([x + 46, y + 14, x + 84, y + 38], fill=(40, 60, 130))
    d.rectangle([x + 190, y + h - 66, x + w - 14, y + h - 26],
                fill=(150, 140, 120))
    d.text((x + 200, y + h - 58), "FORT HOOD", font=font(SANS_B, 18),
           fill=(40, 36, 30))


def scene_tunnel(x, y, w, h):
    # concrete wall, arched tunnel mouth, road, flame and smoke
    d.rectangle([x, y, x + w, y + h], fill=(150, 146, 138))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(80, 78, 74))
    d.pieslice([x + 66, y + 6, x + w - 66, y + h + 40], 180, 360,
               fill=(22, 20, 18))
    d.arc([x + 66, y + 6, x + w - 66, y + h + 40], 180, 360,
          fill=(240, 236, 220), width=5)
    d.line([x + w // 2, y + h - 20, x + w // 2, y + h - 4],
           fill=(240, 220, 80), width=3)
    # flame glow at the tunnel mouth
    d.ellipse([x + w // 2 - 16, y + h - 52, x + w // 2 + 16, y + h - 20],
              fill=(255, 140, 30))
    d.ellipse([x + w // 2 - 8, y + h - 40, x + w // 2 + 8, y + h - 22],
              fill=(255, 210, 90))
    # smoke curling out of the mouth
    for cx, cy, r in [(x + 120, y + 22, 15), (x + 152, y + 10, 19),
                      (x + 186, y + 24, 13)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 203, 197))


def scene_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 140))
    d.polygon([(x, y + h), (x + 90, y + 18), (x + 180, y + h)],
              fill=(170, 120, 70))
    d.polygon([(x + 120, y + h), (x + 230, y + 30), (x + w, y + h)],
              fill=(150, 104, 60))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(120, 88, 56))
    # camp huts + truck
    for hx in (x + 30, x + 90):
        d.rectangle([hx, y + h - 58, hx + 48, y + h - 30], fill=(240, 230, 200))
        d.polygon([(hx - 4, y + h - 58), (hx + 24, y + h - 74),
                   (hx + 52, y + h - 58)], fill=(140, 60, 40))
    d.rectangle([x + 190, y + h - 52, x + 250, y + h - 30], fill=(220, 150, 40))
    d.ellipse([x + 198, y + h - 30, x + 212, y + h - 16], fill=(30, 30, 30))
    d.ellipse([x + 228, y + h - 30, x + 242, y + h - 16], fill=(30, 30, 30))


small_card(24, BY, BW, BH, scene_flag, "UNITED STATES",
           "Fort Hood shooter executed",
           "The US Army has executed Nidal Hasan, the 2009 Fort Hood "
           "shooter — the first US military execution in 65 years.",
           "AP  ·  6 December 2026")
small_card(356, BY, BW, BH, scene_tunnel, "CHINA  ·  FUJIAN",
           "Tunnel tyre fire kills 26",
           "A truck tyre caught fire inside a highway tunnel in Fujian. "
           "Twenty-six people died in the blaze and smoke.",
           "AP  ·  6 December 2026")
small_card(688, BY, BW, BH, scene_mine, "PAKISTAN",
           "Mine camp attacked; eight dead",
           "Baloch militants stormed the camp of the Reko Diq "
           "copper-gold mine. Eight workers were killed.",
           "AP  ·  6 December 2026")

# ---------------------------------------------------------------- footer
d.line([24, 996, 1000, 996], fill=INK, width=1)
d.text((W // 2, 1002), "Sources: Associated Press (AP) and Agence France-Presse (AFP)  ·  All stories dated 6 December 2026",
       font=font(SANS, 14), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/extra-free/makefun-news-image-nenk-repo/entry.png",
         optimize=True)
import os
print("saved", os.path.getsize(
    "/home/hatch/workspace/makefun/extra-free/makefun-news-image-nenk-repo/entry.png"),
    "bytes")
