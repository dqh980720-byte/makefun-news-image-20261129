#!/usr/bin/env python3
"""Paint the front page for Sunday 29 November 2026.

One 1024x1024 broadsheet for the make.fun news-image-20261129
bounty. Six stories, all first reported on 29 November 2026:
Spain's snap election swings right; Pakistan sends troops to
Saudi Arabia; two tankers hit mines in the Strait of Hormuz;
Russia says it downed 1,246 Ukrainian drones; Eisenkot rejects
Netanyahu's unity offer as Israel backs a Gaza force; SpaceX
denies Iran used Starlink in attacks on US forces.

Fixed palette, fonts read from disk, no randomness and no
network, so the output is identical on every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 245, 238)
INK = (20, 20, 20)
RED = (176, 32, 26)
NAVY = (18, 44, 82)
SEA = (24, 68, 110)
GREY = (58, 58, 58)
PALE = (96, 96, 96)
FLAME = (238, 118, 22)
AMBER = (235, 188, 88)
SAND = (206, 164, 104)
DUSK = (52, 62, 78)
FONTS = "/usr/share/fonts/truetype/noto"
FACES = {
    "serif_bold": os.path.join(FONTS, "NotoSerif-Bold.ttf"),
    "serif": os.path.join(FONTS, "NotoSerif-Regular.ttf"),
    "sans_bold": os.path.join(FONTS, "NotoSans-Bold.ttf"),
    "sans": os.path.join(FONTS, "NotoSans-Regular.ttf"),
}

_cache = {}


def face(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FACES[name], size)
    return _cache[key]


canvas = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(canvas)


def hline(y, x0=28, x1=996, thick=2, colour=INK):
    d.line([(x0, y), (x1, y)], fill=colour, width=thick)


def centred(cx, y, text, name, size, colour=INK):
    d.text((cx, y), text, font=face(name, size), fill=colour, anchor="ma")


def wrap(text, name, size, width):
    f = face(name, size)
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(x, y, text, name, size, width, colour, gap=None):
    """Draw wrapped text; return the y just below the last line."""
    step = gap if gap is not None else int(size * 1.18)
    for line in wrap(text, name, size, width):
        d.text((x, y), line, font=face(name, size), fill=colour)
        y += step
    return y


def kicker(x, y, text, size=18):
    d.text((x, y), text, font=face("sans_bold", size), fill=RED)
    return y + int(size * 1.5)


def story(x, y, width, section, head, deck, head_size=29, deck_size=19):
    """One headline block; returns the y below its deck."""
    y = kicker(x, y, section)
    y = block(x, y, head, "sans_bold", head_size, width, INK,
              gap=int(head_size * 1.12))
    y = block(x, y + 8, deck, "sans", deck_size, width, GREY,
              gap=int(deck_size * 1.22))
    return y


# ---- Masthead -------------------------------------------------------
centred(512, 22, "THE WORLD", "serif_bold", 92)
hline(136, thick=4)
centred(512, 144, "SUNDAY  29  NOVEMBER  2026  \u2022  WORLD NEWS IN ONE PAGE",
        "sans_bold", 22)
hline(180, thick=2)

# ---- Lead scene: ballot box under the Spanish colours ---------------
sx, sy, sw, sh = 28, 194, 612, 150
d.rectangle([sx, sy, sx + sw, sy + sh], fill=NAVY)
d.rectangle([sx, sy, sx + sw, sy + 34], fill=RED)
d.rectangle([sx, sy + 34, sx + sw, sy + 62], fill=(252, 191, 0))
d.rectangle([sx, sy + 62, sx + sw, sy + 96], fill=RED)
# ballot box
d.rectangle([sx + 96, sy + 96, sx + 300, sy + 150], fill=PAPER)
d.rectangle([sx + 96, sy + 96, sx + 300, sy + 150], outline=INK, width=3)
d.rectangle([sx + 150, sy + 88, sx + 246, sy + 96], fill=INK)
d.line([(sx + 130, sy + 128), (sx + 168, sy + 148), (sx + 262, sy + 104)],
       fill=RED, width=8)
# ballot slip going in
d.polygon([(sx + 180, sy + 62), (sx + 216, sy + 62), (sx + 216, sy + 92),
           (sx + 180, sy + 92)], fill=PAPER)
d.line([(sx + 188, sy + 74), (sx + 208, sy + 74)], fill=INK, width=3)
# result figures on the right of the scene
d.text((sx + 340, sy + 100), "PP 133  \u2022  VOX 52",
       font=face("sans_bold", 26), fill=PAPER)
d.text((sx + 340, sy + 126), "MAJORITY: 185 OF 350",
       font=face("sans_bold", 19), fill=AMBER)

# ---- Lead story -----------------------------------------------------
y = story(28, 358, 612, "SPAIN  \u2022  ELECTION",
          "SPAIN SWINGS RIGHT AS PP WINS SNAP ELECTION",
          "Feij\u00f3o's People's Party tops the poll and, with Vox, holds a "
          "majority past 176 seats; S\u00e1nchez concedes after eight years "
          "in office \u2014 the far right enters government for the first "
          "time since Franco.",
          head_size=40, deck_size=21)
hline(610, thick=3)

# ---- Right column, story 1: desert scene ---------------------------
bx, by, bw, bh = 660, 194, 336, 64
d.rectangle([bx, by, bx + bw, by + bh], fill=DUSK)
d.ellipse([bx + 260, by + 8, bx + 296, by + 44], fill=AMBER)
d.polygon([(bx, by + bh), (bx + 110, by + 30), (bx + 210, by + bh)],
          fill=SAND)
d.polygon([(bx + 140, by + bh), (bx + 250, by + 40), (bx + 336, by + bh)],
          fill=(184, 142, 84))
d.text((bx + 14, by + 6), "JEDDAH  \u2022  RIYADH",
       font=face("sans_bold", 18), fill=PAPER)
y = story(660, 266, 336, "MIDDLE EAST",
          "PAKISTAN SENDS TROOPS TO SAUDI ARABIA",
          "First deployment under the August defence pact, after Houthi "
          "strikes on Jeddah port and Saudi sites.",
          head_size=28, deck_size=18)

# ---- Right column, story 2: mines in the strait --------------------
y = story(660, y + 14, 336, "STRAIT OF HORMUZ",
          "TWO TANKERS HIT MINES IN THE STRAIT",
          "Iran's Guards Navy reports the strikes; US forces stop a "
          "blockade-runner.",
          head_size=27, deck_size=18)
assert y <= 608, f"right column overflows: ends at {y}"

# ---- Bottom row: three stories --------------------------------------
def bottom(x, width, band, motif, section, head, deck):
    d.rectangle([x, 622, x + width, 722], fill=band)
    motif(x, 622, width)
    story(x, 738, width, section, head, deck, head_size=28, deck_size=19)


def motif_drones(x, y, width):
    for cx, cy in ((x + 60, y + 40), (x + 150, y + 58), (x + 240, y + 34)):
        d.line([(cx - 26, cy), (cx + 26, cy)], fill=PAPER, width=5)
        d.line([(cx, cy - 26), (cx, cy + 26)], fill=PAPER, width=5)
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=AMBER)
    d.text((x + 16, y + 68), "1,246", font=face("sans_bold", 26), fill=PAPER)


def motif_podium(x, y, width):
    d.rectangle([x + 120, y + 66, x + 190, y + 100], fill=PAPER)
    d.rectangle([x + 128, y + 30, x + 182, y + 66], fill=(200, 210, 225))
    d.ellipse([x + 140, y + 12, x + 170, y + 42], fill=PAPER)
    d.text((x + 30, y + 30), "NO", font=face("sans_bold", 44), fill=PAPER)


def motif_dish(x, y, width):
    d.line([(x + 150, y + 92), (x + 150, y + 50)], fill=PAPER, width=6)
    d.arc([x + 100, y + 8, x + 200, y + 92], 270, 90, fill=PAPER, width=8)
    d.arc([x + 78, y - 6, x + 222, y + 106], 280, 80, fill=AMBER, width=4)
    d.arc([x + 56, y - 20, x + 244, y + 120], 285, 75, fill=PAPER, width=3)


bottom(28, 304, (44, 66, 92), motif_drones,
       "UKRAINE WAR",
       "RUSSIA SAYS IT DOWNED 1,246 DRONES",
       "Near-record overnight toll, Moscow says; strikes across Ukraine "
       "kill at least 10, in Zaporizhzhia, Odesa and Kharkiv.")
bottom(360, 304, NAVY, motif_podium,
       "ISRAEL",
       "EISENKOT REJECTS NETANYAHU UNITY OFFER",
       "No more talks on a rotating premiership; the caretaker cabinet "
       "backs a pilot Gaza stabilisation force.")
bottom(692, 304, (96, 26, 22), motif_dish,
       "TECH  \u2022  SPACE",
       "SPACEX DENIES IRAN USED STARLINK IN ATTACKS",
       "Firm calls the Washington Post report \u201cpatently false\u201d; "
       "Trump says it was possible.")

# ---- Footer ---------------------------------------------------------
hline(984, thick=2)
centred(512, 992,
        "Sources: Reuters  \u2022  AP  \u2022  Al Jazeera  \u2022  29 November 2026",
        "sans", 16, PALE)

canvas.save("frontpage.png")
print("saved frontpage.png", canvas.size)
