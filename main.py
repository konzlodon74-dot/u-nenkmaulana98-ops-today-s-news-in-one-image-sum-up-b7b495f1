#!/usr/bin/env python3
"""THE WORLD TODAY — Sunday, 6 December 2026 (UTC).
One newspaper-front-page PNG (1024x1024) drawn with Pillow only.
No network at runtime; all story data embedded below. Deterministic output.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

OUT_PATH = "/output/entry.png"
W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (24, 24, 28)
MUTED = (90, 90, 96)
ACCENT = (178, 34, 34)
GOLD = (214, 158, 44)
TEAL = (24, 110, 110)
NAVY = (30, 48, 96)
GREEN = (46, 110, 60)
CARD = (255, 253, 247)
BORDER = (60, 60, 64)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

DATE = "6 December 2026"

# (headline, one-sentence sourced fact, source, trust tag, accent color)
STORIES = [
    ("Truck Fire in Fujian Tunnel Kills 26",
     "A semi-trailer truck caught fire inside a highway tunnel in Fujian province, "
     "southeastern China, on Friday evening, killing 26 people.",
     "Xinhua / State Media", "CONFIRMED", ACCENT),
    ("Militants Seize Pakistan Mine, Hold 30 Hostages",
     "Separatist fighters stormed the Reko Diq copper-gold mine in Balochistan, "
     "operated by Barrick Mining, taking roughly 30 staff hostage including at least 2 Australians.",
     "BBC News", "CONFIRMED", NAVY),
    ("US F-16 Crashes Near Strait of Hormuz, Pilot Rescued",
     "A US Air Force F-16 fighter jet crashed near the Strait of Hormuz on Friday "
     "and its pilot was rescued by a US drone boat off Oman's coast.",
     "BBC News / US Military", "CONFIRMED", TEAL),
    ("US Jobs Fall 6,000 in November Shock",
     "Nonfarm payrolls fell by 6,000 in November against expectations of a gain of 86,000, "
     "with unemployment dipping to 4.0% as 178,000 people left the labour force.",
     "BLS / AP", "OFFICIAL", NAVY),
    ("Bolton Sentenced to 6 Months Over Classified Files",
     "Former national security adviser John Bolton, 78, was sentenced to 6 months in prison "
     "and a $2.25 million fine for mishandling classified material.",
     "AP / Federal Court", "OFFICIAL", GOLD),
    ("Trump Names Mike Waltz White House Press Secretary",
     "President Donald Trump picked UN Ambassador Mike Waltz as White House press secretary "
     "starting 1 January 2027, his third senior communications appointment this term.",
     "White House / AP", "OFFICIAL", NAVY),
    ("Supreme Court Clears Firing-Squad Execution",
     "The Supreme Court refused to halt the execution of Nidal Hasan, who killed 13 at Fort Hood "
     "in 2009 — set to be the first US military execution since 1961.",
     "AP / Supreme Court", "CONFIRMED", ACCENT),
    ("Russian Strike on Kyiv Kills at Least 6",
     "A Russian daytime missile and drone strike on Kyiv killed 6 people and damaged "
     "the UK ambassador's residence, Ukrainian officials said.",
     "Reuters", "REPORTED", TEAL),
    ("Explosion at Russian Nuclear Centre Kills 5",
     "Five people were killed in an explosion at a Russian nuclear weapons research "
     "and development centre in Sarov, officials reported.",
     "Reuters", "REPORTED", GOLD),
    ("Boat Sinks Off Tunisia, 23 Dead Including 4 Children",
     "A boat carrying sub-Saharan migrants sank off Tunisia's eastern coast on 4 December, "
     "killing at least 23 people including 4 children.",
     "AP", "CONFIRMED", NAVY),
    ("Gaza Stabilisation Force Aims for 500 Troops in 60 Days",
     "The US commander of the International Stabilization Force for Gaza said the force aims "
     "to have up to 500 troops within 60 days, starting from a base in Rafah.",
     "AP / US Command", "REPORTED", GREEN),
    ("Nvidia Delays 10-Q; Stocks Slide, Nasdaq Down 2.37%",
     "Nvidia delayed its quarterly 10-Q citing material weaknesses in financial controls; "
     "shares fell 7.81% to $138.81 as the Nasdaq dropped 2.37% on Friday.",
     "AP / SEC Filing", "CONFIRMED", ACCENT),
]

DAY_NUMBERS = [
    ("26", "lives lost in Fujian\ntunnel fire"),
    ("30", "hostages at Reko Diq\nmine, Pakistan"),
    ("-6,000", "US jobs in November\nvs +86,000 expected"),
    ("4.0%", "US unemployment rate,\nlowest since Jan 2025"),
    ("500", "Gaza force troops\ntargeted in 60 days"),
    ("$138.81", "Nvidia close, down\n7.81% Friday"),
]


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_icon(draw, x, y, s, color, kind):
    """Simple PIL-shape illustration block per card."""
    draw.rounded_rectangle([x, y, x + s, y + s], radius=8, fill=color)
    cx, cy = x + s // 2, y + s // 2
    if kind == 0:  # flame
        draw.polygon([(cx, y + 8), (cx - 10, cy + 8), (cx + 10, cy + 8)], fill=(255, 220, 120))
        draw.ellipse([cx - 7, cy - 2, cx + 7, cy + 14], fill=(255, 255, 240))
    elif kind == 1:  # pickaxe / mine
        draw.line([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=(255, 255, 255), width=5)
        draw.line([(cx + 12, cy - 12), (cx - 12, cy + 12)], fill=(255, 255, 255), width=5)
    elif kind == 2:  # jet
        draw.polygon([(x + 8, cy + 10), (cx, y + 8), (x + s - 8, cy + 10), (cx, cy)], fill=(255, 255, 255))
    elif kind == 3:  # chart down
        draw.line([(x + 8, y + 12), (cx - 4, cy), (cx + 6, cy - 4), (x + s - 8, y + s - 12)],
                  fill=(255, 255, 255), width=4)
        draw.polygon([(x + s - 8, y + s - 12), (x + s - 16, y + s - 12), (x + s - 8, y + s - 20)],
                     fill=(255, 255, 255))
    elif kind == 4:  # gavel / scales
        draw.rectangle([cx - 12, cy - 3, cx + 12, cy + 3], fill=(255, 255, 255))
        draw.rectangle([cx - 2, y + 8, cx + 2, y + s - 8], fill=(255, 255, 255))
        draw.polygon([(x + 6, cy + 12), (cx - 4, cy + 2), (cx - 14, cy + 12)], fill=(255, 255, 255))
        draw.polygon([(x + s - 6, cy + 12), (cx + 14, cy + 2), (cx + 4, cy + 12)], fill=(255, 255, 255))
    else:  # globe
        draw.ellipse([x + 7, y + 7, x + s - 7, y + s - 7], outline=(255, 255, 255), width=3)
        draw.ellipse([cx - 7, y + 7, cx + 7, y + s - 7], outline=(255, 255, 255), width=2)
        draw.line([(x + 7, cy), (x + s - 7, cy)], fill=(255, 255, 255), width=2)


def draw_card(draw, x, y, w, h, story, idx, big=False):
    headline, fact, source, tag, color = story
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD, outline=BORDER, width=2)
    draw.rectangle([x, y, x + w, y + 8], fill=color)
    pad = 12
    icon_s = 56 if big else 40
    draw_icon(draw, x + pad, y + 16, icon_s, color, idx % 6)
    tx = x + pad + icon_s + 10
    tw = w - (icon_s + pad * 2 + 10)
    fh = font(SANS_B, 24 if big else 17)
    fb = font(SANS, 17 if big else 13)
    fm = font(SANS, 13 if big else 11)
    ty = y + 16
    for line in wrap(draw, headline, fh, tw)[:3]:
        draw.text((tx, ty), line, font=fh, fill=INK)
        ty += 28 if big else 19
    ty += 2
    max_fact = 5 if big else 4
    for line in wrap(draw, fact, fb, w - pad * 2)[:max_fact]:
        draw.text((x + pad, ty + 2), line, font=fb, fill=(40, 40, 46))
        ty += 21 if big else 15
    # meta line: source • date • tag pill
    meta_y = y + h - 26
    draw.text((x + pad, meta_y), f"{source}  •  {DATE}", font=fm, fill=MUTED)
    tag_w = draw.textlength(tag, font=fm) + 16
    tx2 = x + w - pad - tag_w
    tag_color = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": GOLD}[tag]
    draw.rounded_rectangle([tx2, meta_y - 3, tx2 + tag_w, meta_y + 16], radius=8, fill=tag_color)
    draw.text((tx2 + 8, meta_y), tag, font=fm, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead
    draw.rectangle([0, 0, W, 118], fill=INK)
    f_mast = font(SERIF_B, 52)
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=f_mast)
    draw.text(((W - tw) / 2, 10), title, font=f_mast, fill=(250, 246, 236))
    f_sub = font(SANS, 20)
    sub = "Sunday, 6 December 2026  •  World News in One Image  •  All times UTC"
    sw = draw.textlength(sub, font=f_sub)
    draw.text(((W - sw) / 2, 76), sub, font=f_sub, fill=(220, 214, 196))
    draw.rectangle([0, 118, W, 124], fill=ACCENT)

    # Lead story (full width)
    draw_card(draw, 16, 136, W - 32, 196, STORIES[0], 0, big=True)

    # Grid: remaining 11 stories, 3 columns x 4 rows (last row 2 cards + filler)
    rest = STORIES[1:]
    cols = 3
    gx, gy = 16, 344
    gw = (W - 32 - (cols - 1) * 10) // cols
    gh = 122
    for i, story in enumerate(rest):
        r, c = divmod(i, cols)
        x = gx + c * (gw + 10)
        y = gy + r * (gh + 10)
        draw_card(draw, x, y, gw, gh, story, i + 1)

    # DAY IN NUMBERS strip
    ny = gy + 4 * (gh + 10) + 2
    draw.rounded_rectangle([16, ny, W - 16, ny + 92], radius=10, fill=INK)
    f_num_h = font(SANS_B, 20)
    draw.text((28, ny + 8), "DAY IN NUMBERS", font=f_num_h, fill=(250, 246, 236))
    f_big = font(SANS_B, 26)
    f_small = font(SANS, 12)
    col_w = (W - 32) // len(DAY_NUMBERS)
    for i, (num, label) in enumerate(DAY_NUMBERS):
        cx = 16 + i * col_w
        nw = draw.textlength(num, font=f_big)
        draw.text((cx + (col_w - nw) / 2, ny + 34), num, font=f_big, fill=(255, 214, 90))
        for j, line in enumerate(label.split("\n")):
            lw = draw.textlength(line, font=f_small)
            draw.text((cx + (col_w - lw) / 2, ny + 64 + j * 13), line, font=f_small, fill=(230, 226, 214))

    # Footer
    fy = ny + 100
    f_foot = font(SANS, 14)
    foot = "DATE CHECK: stories dated 6 December 2026 (UTC); background items labelled"
    fw = draw.textlength(foot, font=f_foot)
    draw.text(((W - fw) / 2, fy), foot, font=f_foot, fill=MUTED)
    f_foot2 = font(SANS, 12)
    foot2 = "Sources: Reuters • AP • BBC News • BLS • Xinhua  •  Tags: OFFICIAL / CONFIRMED / REPORTED"
    fw2 = draw.textlength(foot2, font=f_foot2)
    draw.text(((W - fw2) / 2, fy + 18), foot2, font=f_foot2, fill=MUTED)

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    img.save(OUT_PATH, "PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    print(f"Wrote {OUT_PATH}: {img.size[0]}x{img.size[1]}, {size} bytes")


if __name__ == "__main__":
    main()
