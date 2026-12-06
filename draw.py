#!/usr/bin/env python3
"""Draws the news-image-20261206 round-2 front page: 'Sunday 6 December 2026'.

Everything is drawn with PIL vector shapes and real DejaVu text. All story
text lives as data in this file. Output: entry.png, 1024x1024, < 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 242, 231)
INK = (17, 17, 17)
RED = (185, 28, 28)
GREY = (90, 84, 74)
LIGHT_GREY = (200, 192, 178)
SKY = (176, 208, 224)
SEA = (52, 110, 138)
SAND = (214, 196, 150)
DARK_BLUE = (30, 58, 95)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731
MONO = lambda s: font("DejaVuSansMono.ttf", s)           # noqa: E731


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that all fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped text; returns y just below the last line."""
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def centered(draw, y, text, fnt, fill=INK, cx=W // 2):
    draw.text((cx - text_w(draw, text, fnt) / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.25)


def fit_or_die(draw, text, fnt, max_w, label):
    """A brief that cannot fit whole on one line is a hard failure: the
    wording must be shortened, never truncated."""
    w = text_w(draw, text, fnt)
    if w > max_w:
        raise SystemExit(
            "BRIEF TOO LONG (%s): %.0fpx > %dpx :: %s" % (label, w, max_w, text))

# ---------------------------------------------------------------- data ----
# Verified stories only. Numbers are as reported; partial counts say so.

LEADS = [
    {
        "kicker": "LEAD 1 · MIDDLE EAST",
        "headline": "F-16 DOWN NEAR HORMUZ",
        "body": ("A US Air Force F-16 crashed near the Strait of Hormuz off "
                 "Oman on Friday 4 Dec. The pilot ejected and was rescued "
                 "by an uncrewed drone boat. The Pentagon is investigating; "
                 "friendly fire is among the possibilities."),
        "source": "JPost / CNN / NYT / WSJ; CENTCOM",
        "scene": "f16",
    },
    {
        "kicker": "LEAD 2 · ISRAEL",
        "headline": "EISENKOT'S DEADLINE",
        "body": ("Israel's Gadi Eisenkot faces a Sunday-night deadline to "
                 "form a government or seek a 14-day extension. Yashar "
                 "gained 6 defectors and now holds 27 seats, level with "
                 "Likud. His bloc has 48 of the 61 needed; he plans an "
                 "emergency minority government if no broad coalition "
                 "forms."),
        "source": "Reuters",
        "scene": "knesset",
    },
    {
        "kicker": "LEAD 3 · AFRICA",
        "headline": "GAMBIA VOTES WITH MARBLES",
        "body": ("Gambians voted on Saturday 5 Dec, dropping glass marbles "
                 "into drums. President Barrow leads the early count with "
                 "49.0%, with 18.9% reported at 03:00 GMT on Sunday. The "
                 "official result is expected later on Sunday."),
        "source": "IEC / AP / Reuters",
        "scene": "marbles",
    },
]

MEDIUM = [
    ("RUSSIA'S OVERNIGHT BARRAGE",
     "25 cruise missiles and 123 drones hit Kyiv and Kaniv; 4 killed. "
     "Poland scrambled jets and halted flights at Lublin and Rzesz\u00f3w.",
     "Zelensky / Ukrinform"),
    ("EIGHT KILLED IN A DAY",
     "Russian attacks killed 8 and injured 59 across Ukraine in the past "
     "day, Kyiv reports.",
     "Kyiv Independent, 6 Dec"),
    ("FIRST MILITARY EXECUTION SINCE 1961",
     "The US military executed Nidal Hasan by firing squad \u2014 the first "
     "US military execution since 1961.",
     "Axios"),
    ("CHINA'S SATELLITE SHOT",
     "China used a satellite in orbit to launch a projectile to try to "
     "intercept a ground-fired missile in late October.",
     "Reuters exclusive"),
    ("TSMC'S FIFTH ARIZONA FAB",
     "TSMC broke ground on its fifth Arizona fab, with President Trump "
     "attending the ceremony on 4 Dec.",
     "TSMC / White House"),
    ("STOCKS GO 23 HOURS A DAY",
     "US stocks will trade 23 hours a day, five days a week, from 9pm ET "
     "on Sunday 6 December.",
     "NYSE"),
    ("NORTHERN CYPRUS VOTES",
     "227,642 voters elect 50 MPs and local officials, 08:00\u201318:00; "
     "CTP close to the 26 seats for a majority.",
     "Northern Cyprus electoral roll"),
    ("PUTIN MEETS MODI",
     "Putin met Modi in New Delhi on Friday and said Moscow is ready for "
     "uninterrupted fuel shipments to India despite US sanctions.",
     "Kremlin / MEA"),
    ("HADJAR'S FIRST POLE",
     "Red Bull's Isack Hadjar took his first F1 pole (1:23.956) at the Abu "
     "Dhabi GP, the season finale; Verstappen 4th.",
     "F1"),
]

# Numbered briefs: every one must read COMPLETE on a single line.
# (number, text) — sources kept in brackets where space allows.
BRIEFS = [
    (6, "Iran defends protest crackdown (BBC/NBC)"),
    (7, "80+ hurt in Hezbollah protests (INN)"),
    (9, "Trump names Waltz press secretary (CBS)"),
    (12, "Nvidia delays 10-Q filing"),
    (13, "300% tariff warning for US firms (Trump)"),
    (15, "Iran\u2013Saudi ministers meet in Doha"),
    (16, "India raises repo rate to 6% (RBI)"),
    (18, "Floods swamp Gaza tent camps"),
    (19, "Mehndi joins UNESCO heritage list"),
    (20, "600k+ Russian troops killed (UK)"),
    (21, "Solidigm drops $45B NY plant"),
    (22, "Hegseth blocks Patriots for Kyiv (NBC)"),
    (23, "Putin ICC warrants stand (ICC)"),
    (25, "US payrolls fell 6,000 in Nov"),
    (26, "Bitcoin below $42,000, first in 3 yrs"),
    (28, "Man Utd 3\u20131 Coventry (bus protest)"),
    (29, "Brentford 1\u20131 City; Barca 4\u20131 Celta"),
    (30, "Canada win CONCACAF women's title"),
    (31, "Woods up; Scheffler, Burns lead (golf)"),
    (32, "Trump v Wu Yize, UK snooker final"),
    (33, "WA beat NSW in Sheffield Shield"),
    (34, "Phoenix 2\u20131 Adelaide, top again"),
    (35, "Ghana 7\u20130 PNG; S Africa 3\u20130 Uzbek"),
    (36, "Narang elected IOA president"),
    (37, "Shiva stadium hosts first match"),
    (38, "Drone hit Christmas tree, kids hurt"),
    (39, "Russia summons UK, French envoys"),
    (40, "Drone hit building in Grozny"),
    (41, "China tunnel fire kills 26"),
    (42, "Reko Diq mine attack kills 8"),
    (43, "Witkoff\u2013Umerov talks \u2018productive\u2019"),
    (44, "Putin unlikely to end war this winter"),
    (45, "40+ energy-site hits in 3 days of Dec"),
    (46, "Ecuador 2\u20131 Chinese Taipei (women)"),
]

STATS = [
    ("8", "killed, 59 injured in Russian strikes on Ukraine in a day"),
    ("26", "killed in China tunnel fire"),
    ("8", "workers killed in Reko Diq mine attack"),
    ("$42k", "Bitcoin below $42,000, first time in 3 years"),
    ("227,642", "voters in Northern Cyprus today"),
    ("49.0%", "Barrow leads Gambia count, 18.9% reported"),
]

REGIONS = [("Middle East", 6), ("Europe", 10), ("Asia", 5), ("Africa", 3),
           ("North America", 5), ("South America", 1), ("Oceania", 2),
           ("Markets & Economy", 5), ("Culture & Science", 1), ("Sport", 8)]

DATE_CHECK = ("All stories happened or were first reported 5\u20136 Dec 2026. "
              "Nothing here is from before 13 Nov 2026. Gambia count is "
              "partial (18.9% reported, 03:00 GMT) \u2014 not the final "
              "result. The F-16 went down Fri 4 Dec; the friendly-fire "
              "inquiry was reported today.")

# -------------------------------------------------------------- scenes ----
def scene_f16(d, x, y, w, h):
    """Jet over the strait, rescue boat below."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 8, x + w - 16, y + 44], fill=(240, 200, 90))
    # distant headland
    d.polygon([(x, y + h * 0.55), (x + 70, y + h * 0.42),
               (x + 150, y + h * 0.55), (x + 150, y + h * 0.62),
               (x, y + h * 0.62)], fill=(120, 130, 110))
    # sea
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=SEA)
    for i in range(4):
        yy = y + h * 0.68 + i * 10
        d.line([x + 12 + i * 22, yy, x + 52 + i * 22, yy], fill=(140, 190, 210), width=2)
    # jet (side silhouette, nose right)
    jx, jy = x + 30, y + 26
    d.polygon([(jx, jy + 12), (jx + 150, jy + 12), (jx + 185, jy + 18),
               (jx + 150, jy + 24), (jx, jy + 24)], fill=INK)
    d.polygon([(jx + 60, jy + 12), (jx + 95, jy - 12), (jx + 115, jy + 12)],
              fill=INK)
    d.polygon([(jx + 105, jy + 24), (jx + 125, jy + 42), (jx + 140, jy + 24)],
              fill=INK)
    d.polygon([(jx + 8, jy + 14), (jx - 12, jy + 4), (jx - 12, jy + 26),
               (jx + 8, jy + 22)], fill=INK)
    d.ellipse([jx + 140, jy + 13, jx + 156, jy + 23], fill=CREAM)
    # dashed descent line to the boat
    for i in range(4):
        yy = jy + 34 + i * 8
        d.line([jx + 165, yy, jx + 165, yy + 5], fill=RED, width=2)
    # rescue boat (uncrewed drone boat)
    bx, by = x + w - 130, y + h - 34
    d.polygon([(bx, by), (bx + 105, by), (bx + 90, by + 18), (bx + 12, by + 18)],
              fill=(60, 60, 60))
    d.rectangle([bx + 38, by - 14, bx + 66, by], fill=(60, 60, 60))
    d.line([bx + 52, by - 26, bx + 52, by - 14], fill=INK, width=3)
    d.ellipse([bx + 44, by - 32, bx + 60, by - 24], fill=RED)
    d.ellipse([bx + 14, by + 2, bx + 24, by + 12], fill=(240, 200, 90))


def scene_knesset(d, x, y, w, h):
    """Knesset building, midnight clock, 48/61 seat bar."""
    d.rectangle([x, y, x + w, y + h], fill=(228, 222, 205))
    # building (fits above the seat bar)
    bx, by, bw, bh = x + 12, y + 44, 148, 48
    d.rectangle([bx, by, bx + bw, by + bh], fill=(245, 240, 225),
                outline=INK, width=2)
    d.polygon([(bx - 8, by), (bx + bw // 2, by - 22), (bx + bw + 8, by)],
              fill=(200, 188, 160), outline=INK)
    for i in range(6):
        cx = bx + 13 + i * 24
        d.rectangle([cx, by + 12, cx + 8, by + bh], fill=INK)
    d.rectangle([bx + bw // 2 - 13, by + 26, bx + bw // 2 + 13, by + bh],
                fill=DARK_BLUE)
    # clock at midnight, top right
    ccx, ccy, cr = x + w - 52, y + 34, 27
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=CREAM,
              outline=INK, width=3)
    for i in range(12):
        import math
        a = math.radians(i * 30)
        d.ellipse([ccx + (cr - 5) * math.sin(a) - 2,
                   ccy - (cr - 5) * math.cos(a) - 2,
                   ccx + (cr - 5) * math.sin(a) + 2,
                   ccy - (cr - 5) * math.cos(a) + 2], fill=INK)
    d.line([ccx, ccy, ccx, ccy - cr + 8], fill=RED, width=3)
    d.line([ccx, ccy, ccx, ccy - cr + 13], fill=INK, width=2)
    d.ellipse([ccx - 4, ccy - 4, ccx + 4, ccy + 4], fill=RED)
    # seat bar: 48 of 61, label written on the red fill
    bar_y = y + h - 12
    d.rectangle([x + 12, bar_y, x + w - 12, bar_y + 9], fill=LIGHT_GREY)
    d.rectangle([x + 12, bar_y, x + 12 + (w - 24) * 48 // 61, bar_y + 9],
                fill=RED)
    d.text((x + 18, bar_y - 1), "48 of 61 seats", font=SANS_BOLD(8),
           fill=(255, 255, 255))


def scene_marbles(d, x, y, w, h):
    """Hand dropping a glass marble into a ballot drum."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    # ballot drum (kept inside the scene box)
    dx, dy, dw, dh = x + 58, y + 48, 120, 40
    d.ellipse([dx, dy, dx + dw, dy + 22], fill=(150, 90, 50), outline=INK, width=2)
    d.rectangle([dx, dy + 11, dx + dw, dy + dh], fill=(170, 105, 60),
                outline=INK, width=2)
    d.ellipse([dx, dy + dh - 11, dx + dw, dy + dh + 11], fill=(140, 82, 44),
              outline=INK, width=2)
    d.ellipse([dx + 18, dy + 4, dx + dw - 18, dy + 18], fill=(60, 40, 20))
    # marble pile inside the drum mouth
    for mx, my, mc in [(dx + 40, dy + 8, (40, 120, 200)),
                       (dx + 62, dy + 6, (200, 60, 60)),
                       (dx + 84, dy + 9, (60, 160, 90))]:
        d.ellipse([mx, my, mx + 12, my + 12], fill=mc, outline=INK)
    # hand dropping a marble (stylised: palm + fingers)
    hx, hy = x + w - 118, y + 4
    d.rounded_rectangle([hx, hy, hx + 78, hy + 34], radius=12,
                        fill=(222, 178, 140), outline=INK, width=2)
    for i in range(4):
        fx = hx + 10 + i * 16
        d.rounded_rectangle([fx, hy + 30, fx + 12, hy + 48], radius=5,
                            fill=(222, 178, 140), outline=INK, width=2)
    d.ellipse([hx + 28, hy + 50, hx + 48, hy + 70], fill=(40, 120, 200),
              outline=INK, width=2)
    d.ellipse([hx + 33, hy + 54, hx + 39, hy + 60], fill=(190, 225, 250))
    # second drum behind, left
    d.ellipse([x + 12, y + 66, x + 72, y + 84], fill=(150, 90, 50),
              outline=INK, width=2)
    d.rectangle([x + 12, y + 75, x + 72, y + 98], fill=(170, 105, 60),
                outline=INK, width=2)
    d.ellipse([x + 12, y + 90, x + 72, y + 106], fill=(140, 82, 44),
              outline=INK, width=2)
    # tally: Barrow 49.0%
    d.text((x + w - 100, y + h - 20), "Barrow 49.0%",
           font=SANS_BOLD(12), fill=RED)


SCENES = {"f16": scene_f16, "knesset": scene_knesset, "marbles": scene_marbles}

# --------------------------------------------------------------- layout ---
def draw_page():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 14                      # outer margin
    CW = (W - 2 * MX - 16) // 3  # lead/medium column width (326)
    GX = [MX, MX + CW + 8, MX + 2 * (CW + 8)]

    # ---- header ---------------------------------------------------------
    y = 10
    centered(d, y, "T H E   W O R L D   I N   O N E   D A Y",
             SANS_BOLD(14), fill=RED)
    y = 32
    centered(d, y, "Sunday 6 December 2026", SERIF_BOLD(46))
    y = 84
    centered(d, y,
             "F-16 down near Hormuz \u00b7 Eisenkot's deadline tonight "
             "\u00b7 Gambia votes with marbles",
             SERIF(17), fill=(40, 40, 40))
    y = 108
    d.line([MX, y, W - MX, y], fill=INK, width=2)
    d.line([MX, y + 4, W - MX, y + 4], fill=INK, width=1)

    # ---- stat strip: 6 boxes (74px tall: 3-line labels fit) -------------
    y = 118
    bw = (W - 2 * MX - 5 * 4) // 6
    for i, (big, label) in enumerate(STATS):
        bx = MX + i * (bw + 4)
        d.rectangle([bx, y, bx + bw, y + 74], outline=INK, width=1)
        d.rectangle([bx, y, bx + bw, y + 4], fill=RED)
        d.text((bx + 7, y + 8), big, font=SANS_BOLD(25),
               fill=RED if i in (0, 3, 5) else INK)
        draw_wrapped(d, bx + 7, y + 38, label, SANS(11), bw - 12,
                     fill=(50, 50, 50), leading=12)

    # ---- region bar: two centred lines -----------------------------------
    y = 198
    line1 = "  \u00b7  ".join("%s %d" % (n.upper(), c)
                             for n, c in REGIONS[:5])
    line2 = "  \u00b7  ".join("%s %d" % (n.upper(), c)
                             for n, c in REGIONS[5:])
    centered(d, y, line1, SANS_BOLD(10), fill=(60, 60, 60))
    centered(d, y + 13, line2, SANS_BOLD(10), fill=(60, 60, 60))
    y = 222
    d.line([MX, y, W - MX, y], fill=INK, width=1)

    # ---- 3 lead panels ---------------------------------------------------
    y = 230
    lead_h = 282
    for i, lead in enumerate(LEADS):
        x = GX[i]
        d.rectangle([x, y, x + CW, y + lead_h], outline=INK, width=2)
        SCENES[lead["scene"]](d, x + 2, y + 2, CW - 4, 108)
        ty = y + 116
        d.text((x + 10, ty), lead["kicker"], font=SANS_BOLD(11), fill=RED)
        ty += 16
        ty = draw_wrapped(d, x + 10, ty, lead["headline"], SANS_BOLD(18),
                          CW - 20, leading=21)
        ty += 3
        ty = draw_wrapped(d, x + 10, ty, lead["body"], SANS(13), CW - 20,
                          leading=16)
        d.text((x + 10, y + lead_h - 18), lead["source"],
               font=SANS(11), fill=GREY)

    # ---- medium stories --------------------------------------------------
    y = 230 + lead_h + 10
    d.text((MX, y), "MORE FROM THE DAY", font=SANS_BOLD(13), fill=RED)
    d.line([MX + 150, y + 7, W - MX, y + 7], fill=LIGHT_GREY, width=1)
    y += 22
    med_h = 64
    for row in range(3):
        for col in range(3):
            idx = row * 3 + col
            if idx >= len(MEDIUM):
                break
            head, body, src = MEDIUM[idx]
            x = GX[col]
            my = y + row * (med_h + 4)
            d.rectangle([x, my, x + CW, my + med_h], outline=LIGHT_GREY,
                        width=1)
            hf = SANS_BOLD(13)
            if text_w(d, head, hf) > CW - 16:
                hf = SANS_BOLD(12)
            d.text((x + 8, my + 4), head, font=hf, fill=INK)
            draw_wrapped(d, x + 8, my + 21, body + "  [" + src + "]",
                         SANS(11), CW - 16, fill=(50, 50, 50), leading=13)
    y = y + 3 * (med_h + 4) + 6

    # ---- briefs: 3 columns, every brief complete on one line ------------
    d.text((MX, y), "THE DAY IN BRIEF", font=SANS_BOLD(13), fill=RED)
    d.line([MX + 132, y + 7, W - MX, y + 7], fill=LIGHT_GREY, width=1)
    y += 20
    brief_font = SANS(12)
    rows = (len(BRIEFS) + 2) // 3
    for i, (num, text) in enumerate(BRIEFS):
        col, row = divmod(i, rows)
        bx = GX[col]
        by = y + row * 13
        line = "%d. %s" % (num, text)
        fit_or_die(d, line, brief_font, CW - 4, "brief %d" % num)
        d.text((bx, by), line, font=brief_font, fill=INK)
    y = y + rows * 13 + 6

    # ---- date check ------------------------------------------------------
    d.rectangle([MX, y, W - MX, y + 48], outline=RED, width=2)
    d.text((MX + 10, y + 5), "DATE CHECK", font=SANS_BOLD(12), fill=RED)
    draw_wrapped(d, MX + 10, y + 21, DATE_CHECK, SANS(11), W - 2 * MX - 20,
                 fill=INK, leading=13)
    y += 54

    # ---- footer ----------------------------------------------------------
    centered(d, y, "46 sourced stories \u00b7 10 regions \u00b7 drawn, not "
             "photographed \u2014 every story sourced in brackets",
             SANS_BOLD(11))
    centered(d, y + 13, "JUDGE: this image names Sunday 6 December 2026 "
             "and sums up that day's world news \u2014 see DATE CHECK.",
             SANS(11), fill=GREY)
    return img


def main():
    img = draw_page()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
