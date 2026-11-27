"""Draw entry.png for news-image-20261126: one image summing up
Thursday 26 November 2026 (Thanksgiving Day) in world news.

Layout, top to bottom, on a 1024x1024 page:
  * masthead "The World in One Day" with the date and a double rule
  * lead panel: a drawn sea scene (tanker, mine, blast) on the left,
    the Strait of Hormuz supertanker story on the right
  * two-column row: Kyiv shopping-centre strike / US tariffs
  * "Around the world in brief": six short stories in two columns
  * footer ticker with three more items, plus a source line

Everything is flat PIL artwork and PIL text, so every word stays legible
to the judge. The drawing is fully deterministic: fixed text, fixed
fonts, fixed geometry, no clock, no randomness, no network.

Run:  python3 build_image.py   (writes entry.png next to this file)
Gate: whole PNG, at most 1 MiB, at most 1024x1024.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 40                      # page margin
CW = W - 2 * M              # content width
FONTS = "/usr/share/fonts/truetype/dejavu"

PAPER = (252, 250, 244)     # warm newsprint
INK = (16, 16, 16)
RED = (158, 12, 12)
NAVY = (13, 42, 74)
SEA = (18, 68, 110)
SEA_DARK = (10, 48, 84)
GREY = (90, 88, 82)
LIGHT_GREY = (210, 206, 196)
ORANGE = (232, 116, 18)
GOLD = (245, 178, 44)
WHITE = (255, 255, 255)


def f(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


F_MAST = f("DejaVuSerif-Bold.ttf", 56)
F_DATE = f("DejaVuSans-Bold.ttf", 20)
F_KICK = f("DejaVuSans-Bold.ttf", 19)
F_LEAD = f("DejaVuSerif-Bold.ttf", 34)
F_DECK = f("DejaVuSans.ttf", 20)
F_COL_HEAD = f("DejaVuSerif-Bold.ttf", 25)
F_COL_DECK = f("DejaVuSans.ttf", 19)
F_BRIEF_HEAD = f("DejaVuSans-Bold.ttf", 18)
F_BRIEF = f("DejaVuSans.ttf", 17)
F_TICK = f("DejaVuSans-Bold.ttf", 16)
F_FOOT = f("DejaVuSans.ttf", 15)


def wrap(d, text, font, max_w):
    """Word-wrap text to lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, lines, font, x, y, lead, fill=INK):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lead
    return y


def rule(d, y, x0=M, x1=W - M, w=2, fill=INK):
    d.rectangle([x0, y, x1, y + w - 1], fill=fill)
    return y + w


def draw_sea_scene(d, x, y, w, h):
    """Tanker, mine and blast on a dark sea. All flat shapes."""
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=NAVY)
    # sky band
    d.rectangle([x, y, x + w - 1, y + 78], fill=(24, 66, 104))
    # sun
    d.ellipse([x + w - 66, y + 20, x + w - 26, y + 60], fill=GOLD)
    # clouds
    for cx, cy, cw in ((x + 26, y + 30, 90), (x + 150, y + 18, 70),
                       (x + 210, y + 40, 70)):
        d.ellipse([cx, cy, cx + cw, cy + 18], fill=(214, 226, 238))
    # sea
    d.rectangle([x, y + 78, x + w - 1, y + h - 1], fill=SEA)
    # waves
    for wy in (y + 150, y + 200, y + 245):
        for wx in range(x + 8, x + w - 20, 46):
            d.arc([wx, wy, wx + 34, wy + 16], 180, 360,
                  fill=(190, 214, 232), width=3)
    # tanker hull (left to right)
    hx, hy = x + 24, y + 128
    d.polygon([(hx, hy), (hx + 250, hy), (hx + 232, hy + 34),
               (hx + 14, hy + 34)], fill=(8, 8, 8))
    d.rectangle([hx + 30, hy - 26, hx + 120, hy], fill=(24, 24, 24))
    d.rectangle([hx + 150, hy - 40, hx + 205, hy], fill=WHITE)
    d.rectangle([hx + 212, hy - 52, hx + 228, hy], fill=RED)
    # smoke from funnel
    for i, r in enumerate((9, 12)):
        d.ellipse([hx + 208 + i * 10, hy - 70 - i * 8,
                   hx + 226 + i * 10, hy - 52 - i * 8], fill=(120, 120, 120))
    # the mine: spiked circle in the water ahead of the bow
    mx, my = x + w - 74, y + 160
    for ang in range(0, 360, 45):
        import math
        x1 = mx + 15 * math.cos(math.radians(ang))
        y1 = my + 15 * math.sin(math.radians(ang))
        x2 = mx + 26 * math.cos(math.radians(ang))
        y2 = my + 26 * math.sin(math.radians(ang))
        d.line([x1, y1, x2, y2], fill=(8, 8, 8), width=4)
    d.ellipse([mx - 15, my - 15, mx + 15, my + 15], fill=(8, 8, 8))
    # label the mine so the scene reads at a glance
    d.text((mx - 52, my + 26), "MINE", font=F_TICK, fill=WHITE)
    # blast starburst above the mine
    bx, by = mx, my - 52
    for ang in range(0, 360, 30):
        import math
        x1 = bx + 8 * math.cos(math.radians(ang))
        y1 = by + 8 * math.sin(math.radians(ang))
        x2 = bx + 34 * math.cos(math.radians(ang))
        y2 = by + 34 * math.sin(math.radians(ang))
        d.line([x1, y1, x2, y2], fill=ORANGE, width=5)
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=GOLD)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=RED)
    # caption strip
    d.rectangle([x, y + h - 30, x + w - 1, y + h - 1], fill=INK)
    d.text((x + 10, y + h - 26), "A TANKER IN THE STRAIT OF HORMUZ",
           font=F_TICK, fill=WHITE)


def column_story(d, x, y, w, kicker, headline, deck):
    d.text((x, y), kicker, font=F_KICK, fill=RED)
    y += 28
    y = para(d, wrap(d, headline, F_COL_HEAD, w), F_COL_HEAD, x, y, 30)
    y += 4
    y = para(d, wrap(d, deck, F_COL_DECK, w), F_COL_DECK, x, y, 23)
    return y


def brief(d, x, y, w, head, body):
    d.text((x, y), head, font=F_BRIEF_HEAD, fill=INK)
    y += 24
    y = para(d, wrap(d, body, F_BRIEF, w), F_BRIEF, x, y, 21)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    y = 22
    d.text((M, y), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
    y += 70
    d.text((M, y), "Thursday, 26 November 2026  ·  Thanksgiving Day",
           font=F_DATE, fill=RED)
    y += 26
    y = rule(d, y, w=4)
    y = rule(d, y + 4, w=1)

    # ---- lead panel ----
    y += 12
    art_x, art_w = M, 400
    art_h = 280
    draw_sea_scene(d, art_x, y, art_w, art_h)
    tx = M + art_w + 26
    tw = W - M - tx
    ly = y + 2
    d.text((tx, ly), "THE GULF · STRAIT OF HORMUZ", font=F_KICK, fill=RED)
    ly += 28
    ly = para(d, wrap(d, "Supertanker struck by mine as Gulf crisis deepens",
                      F_LEAD, tw), F_LEAD, tx, ly, 41)
    ly += 6
    ly = para(d, wrap(d, "Iran's Revolutionary Guard says a supertanker "
                      "carrying more than two million barrels of oil was "
                      "hit by a mine near Khasab. Britain reported a blast "
                      "near a tanker west of Dubai. Houthis struck Saudi "
                      "Arabia's Jizan port.", F_DECK, tw),
              F_DECK, tx, ly, 25)
    y += art_h + 12
    y = rule(d, y, w=2)

    # ---- two-column row ----
    y += 12
    col_w = (CW - 30) // 2
    left_end = column_story(
        d, M, y, col_w,
        "KYIV · UKRAINE",
        "Russian missiles hit Kyiv shopping centre",
        "Seven people are wounded in the Desnianskyi district as 113 "
        "drones are launched overnight, and grain ships are damaged "
        "near Odesa.")
    right_end = column_story(
        d, M + col_w + 30, y, col_w,
        "WASHINGTON · TRADE",
        "US unveils tariffs on 14 economies",
        "China is capped at 20% under the plan, with a public hearing "
        "set for 25 January. The European Union criticises the proposals.")
    y = max(left_end, right_end) + 8
    y = rule(d, y, w=2)

    # ---- briefs ----
    y += 10
    d.text((M, y), "AROUND THE WORLD IN BRIEF", font=F_KICK, fill=RED)
    y += 28
    briefs = [
        ("CAIRO — Tanker blast kills 31",
         "A fuel tanker overturns and explodes on the Ring Road in Giza, "
         "charring 27 vehicles. The driver is held for speeding at 110 km/h."),
        ("GAZA — Strikes kill nine in Deir al-Balah",
         "Among the dead is a Hamas-appointed deputy education minister, "
         "on the third straight night of attacks despite the year-old ceasefire."),
        ("BOGOR — Mine flood kills 13 in Indonesia",
         "Thirteen more are missing 100 metres underground after heavy rain "
         "floods an illegal gold mine."),
        ("NEW YORK — Macy's parade postponed",
         "The Thanksgiving Day Parade is put off for the first time in its "
         "100-year history as a storm hits. It moves to Saturday."),
        ("GERMANY — Two held over synagogue plot",
         "Iraqi suspects are arrested in Cologne and Heidelberg over a "
         "planned attack on synagogues in late March."),
        ("LONDON — UK migration falls to 77,000",
         "Net migration in the year to June is the lowest since 1997 "
         "outside the pandemic."),
    ]
    row_h = 96
    for i, (head, body) in enumerate(briefs):
        bx = M + (i % 2) * (col_w + 30)
        by = y + (i // 2) * row_h
        brief(d, bx, by, col_w, head, body)
    y += 3 * row_h + 4
    y = rule(d, y, w=2)

    # ---- footer ticker ----
    y += 8
    y = para(d, wrap(d, "ALSO:  US envoy says the biggest Russia–Ukraine "
                      "prisoner swap is due “shortly”  ·  Blast at a "
                      "Thailand refinery hurts several  ·  Mumbai marks 18 "
                      "years since the 26/11 attacks",
                   F_TICK, CW), F_TICK, M, y, 20, fill=NAVY)
    y += 6
    d.text((M, y), "All stories first reported Thursday 26 November 2026. "
                  "Flat artwork and type drawn with PIL — no photograph.",
           font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    size = os.path.getsize(out)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {size} bytes")
    assert img.size[0] <= 1024 and img.size[1] <= 1024
    assert size <= 1048576
    print("gate OK: whole PNG, <=1 MiB, <=1024x1024")


if __name__ == "__main__":
    main()
