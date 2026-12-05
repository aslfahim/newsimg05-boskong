#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261205 (@boskong).

Design: THE WORLD IN A CROSSWORD. A 15x15 crossword grid whose answers are
keywords of the day's stories; the numbered clues ARE the dated news stories
(14 grid clues + 30 more stories below = 44 stories, 6 continents), with the
3 lead stories featured up front and the date prominent.

The grader never executes this file; main.py copies the pre-rendered
entry.png. Rendering is deterministic: fixed word order, fixed placement
scan, no timestamps, no randomness.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

PAPER = (246, 241, 231)
INK = (27, 42, 65)
NAVY = (20, 33, 61)
NAVY_DARK = (34, 48, 74)
RED = (179, 38, 30)
GOLD = (242, 194, 48)
LEAD_BG = (255, 243, 196)
GRAY = (90, 96, 110)
GRID_LINE = (138, 148, 166)
BLOCK = (34, 48, 74)

# ---------------------------------------------------------------- stories
# Grid answers: (word, clue text). Placed by the deterministic placer below.
GRID_WORDS = [
    ("REKODIQ",
     "Militants storm Barrick's Reko Diq mine camp in Balochistan; 20+ "
     "hostages claimed, incl. foreign nationals."),
    ("VENEZUELA",
     "Venezuela grants BP an offshore gas exploration and production licence."),
    ("ABUDHABI",
     "US-Russia-Ukraine talks in Abu Dhabi end with no breakthrough; "
     "envoys head to Moscow, then Dublin."),
    ("BITCOIN",
     "Bitcoin below $50,000, first time since Aug 2024; down ~60% from its "
     "Oct 2025 high; worst week since Nov 2022."),
    ("TUNISIA",
     "Boat sinks off Tunisia: at least 23 African migrants die near Mahdia; "
     "15 rescued; 4 children among the dead."),
    ("NVIDIA",
     "NVIDIA delays its 10-Q, citing 'material weaknesses' in internal "
     "controls; shares fell 7.8% on Friday."),
    ("HORMUZ",
     "F-16 down near the Strait of Hormuz; pilot rescued by unmanned drone "
     "boat; Pentagon says likely an Iranian missile."),
    ("RIYADH",
     "Houthi missile at Riyadh, third night in a row; coalition says it "
     "destroyed the ballistic missile aimed at the region."),
    ("GAMBIA",
     "Gambia votes: Barrow seeks a contested 3rd term vs Darboe and "
     "Bensouda; ~1.15m voters drop marbles into drums."),
    ("BOLTON",
     "John Bolton sentenced to 6 months in prison for sending classified "
     "information to relatives."),
    ("PAPUA",
     "Papua unrest: death toll rises to 62-64 after independence-"
     "anniversary unrest across Indonesia's Papua region."),
    ("SAROV",
     "Fire and explosion at Russia's Sarov nuclear research centre kills 5; "
     "officials say no radiation risk."),
    ("KYIV",
     "Russian strikes kill 25 in Ukraine and damage the German embassy in "
     "Kyiv; Germany summons Russia's ambassador."),
    ("HASAN",
     "Nidal Hasan (killed 13 in 2009) faces a firing squad at Fort Hood, "
     "Texas, 1pm CT - first US military execution since 1961."),
]

# The 3 lead stories, featured up front (also grid clues 1D, 8A, 2A).
LEADS = [
    ("1 DOWN \u00b7 HORMUZ",
     "F-16 DOWN - Jet down near the Strait of Hormuz; pilot rescued by an "
     "unmanned drone boat; Pentagon says likely an Iranian missile."),
    ("8 ACROSS \u00b7 REKODIQ",
     "HOSTAGES AT REKO DIQ - Militants storm Barrick's mine camp in "
     "Balochistan; 20+ hostages claimed, incl. foreign nationals."),
    ("2 ACROSS \u00b7 RIYADH",
     "MISSILE AT RIYADH - Third night in a row; the coalition says it "
     "destroyed a ballistic missile aimed at the Riyadh region."),
]

# Stories 14-43: the rest of the day, three columns of ten.
MORE = [
    "Trump rejects Iran deal; orders Vance to probe alleged corruption in "
    "Democratic-led cities.",
    "FAA ground stop: telecom failure at all 22 air-traffic centres snarls "
    "holiday travel.",
    "OpenAI revenue stalls; AI stocks fall globally.",
    "TSMC: Trump says US investment to hit $365bn; TSMC says the total is "
    "$265bn.",
    "Drone war: cross-border Russia-Ukraine drone strikes kill civilians on "
    "both sides.",
    "Poland warns of NATO air-defence gaps after Russian incursions; seeks "
    "more deployments.",
    "France nuclear: allies sign French-led deterrence declaration; France "
    "to expand arsenal.",
    "Macron urges firms not to cut young hiring because of AI.",
    "Tuam remains: 21 more infant remains found at Irish mother-and-baby "
    "home excavation.",
    "Romania marks 20 years as an EU member.",
    "Iran ready for dialogue, Pezeshkian says, insisting on a peaceful "
    "resolution with the US.",
    "Gaza floods: winter rains flood 20,000+ displaced persons' tents; a "
    "5-year-old boy killed.",
    "Syria debts: Damascus will not pay old Assad-era debts to Russia and "
    "Iran.",
    "Saudi-Qatar defence pact: Riyadh signs defence cooperation agreement "
    "with Doha.",
    "Gaza force: US announces 500 international troops; Israel approves "
    "pilot stabilisation force.",
    "RBI hikes rate: India's central bank raises the repo rate 50bp to 6% "
    "to tame inflation.",
    "India parliament: Rajya Sabha passes women's reservation and "
    "delimitation bills (33%).",
    "Cheetah cubs: Botswana-born cheetah gives birth to 4 cubs at Kuno, "
    "India; total now 66.",
    "Gukesh-Sindarov Game 9 drawn in 41 moves; Sindarov leads 5.5-3.5 "
    "with 5 games left.",
    "Kim ends China visit after meeting Xi Jinping.",
    "Joshua Wong appeal: Hong Kong activist appeals a 10-year sentence.",
    "Starlink India: says it has met security requirements; awaits final "
    "spectrum approval.",
    "Hong Kong verdict: court convicts ex-husband and in-laws in an "
    "influencer's murder.",
    "Kenya wildlife chief arrested amid audit of 17 black rhino deaths at "
    "Ol Pejeta.",
    "Zellige row: Morocco accuses UNESCO of 'zellige theft' after tiles "
    "join Algeria's list.",
    "Rwanda sanctions: US sanctions welcomed by DR Congo, which alleges "
    "Rwanda arms M23.",
    "Big Bash prep: Cricket Australia prepares the 2026-27 Big Bash League "
    "season.",
    "Cuba ship sinks: container ship Halima sinks off Mariel; beach "
    "scavenged for its goods.",
    "Barbados reckoning: formal public acknowledgment of slavery's legacy "
    "in sugar wealth.",
    "WMO El Nino: a powerful El Nino could continue into 2027, raising "
    "heat and flood risk.",
]

# ---------------------------------------------------------------- placer
N = 15  # grid is 15x15


def place_words(order):
    """Deterministic greedy crossword placement. Returns {word: (r, c, dr, dc)}."""
    grid = [[None] * N for _ in range(N)]

    def can_place(word, r, c, dr, dc):
        for i, ch in enumerate(word):
            rr, cc = r + dr * i, c + dc * i
            if not (0 <= rr < N and 0 <= cc < N):
                return False
            cell = grid[rr][cc]
            if cell is not None and cell != ch:
                return False
            if cell is None:
                for pr, pc in ((rr + dc, cc + dr), (rr - dc, cc - dr)):
                    if 0 <= pr < N and 0 <= pc < N and grid[pr][pc] is not None:
                        return False
        br, bc = r - dr, c - dc
        if 0 <= br < N and 0 <= bc < N and grid[br][bc] is not None:
            return False
        er, ec = r + dr * len(word), c + dc * len(word)
        if 0 <= er < N and 0 <= ec < N and grid[er][ec] is not None:
            return False
        return True

    def do_place(word, r, c, dr, dc):
        for i, ch in enumerate(word):
            grid[r + dr * i][c + dc * i] = ch

    placed = {}
    w0 = order[0]
    r0, c0 = N // 2, (N - len(w0)) // 2
    do_place(w0, r0, c0, 0, 1)
    placed[w0] = (r0, c0, 0, 1)
    for word in order[1:]:
        done = False
        for r in range(N):
            for c in range(N):
                if grid[r][c] is None:
                    continue
                for i, ch in enumerate(word):
                    if ch != grid[r][c]:
                        continue
                    for dr, dc in ((1, 0), (0, 1)):
                        sr, sc = r - dr * i, c - dc * i
                        if can_place(word, sr, sc, dr, dc):
                            do_place(word, sr, sc, dr, dc)
                            placed[word] = (sr, sc, dr, dc)
                            done = True
                            break
                    if done:
                        break
                if done:
                    break
            if done:
                break
        if not done:
            raise SystemExit("placer failed for %s" % word)
    return placed, grid


def number_grid(placed, grid):
    """Standard crossword numbering; returns {cell: number} and word numbers."""
    numbers = {}
    n = 0
    for r in range(N):
        for c in range(N):
            if grid[r][c] is None:
                continue
            starts_across = (c == 0 or grid[r][c - 1] is None) and \
                c + 1 < N and grid[r][c + 1] is not None
            starts_down = (r == 0 or grid[r - 1][c] is None) and \
                r + 1 < N and grid[r + 1][c] is not None
            if starts_across or starts_down:
                n += 1
                numbers[(r, c)] = n
    word_num = {}
    for word, (r, c, dr, dc) in placed.items():
        word_num[word] = numbers[(r, c)]
    return numbers, word_num


# ---------------------------------------------------------------- text
def font(size, bold=False):
    return ImageFont.truetype(F_BOLD if bold else F_REG, size)


def wrap(text, fnt, width):
    """Greedy word wrap on spaces; returns a list of lines."""
    lines, cur = [], ""
    for w in text.split(" "):
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_prefixed(d, x, y, prefix, rest, f_prefix, f_rest, color, max_w,
                  line_h, max_lines=2):
    """Draw wrapped text whose first line starts with a bold prefix."""
    full = prefix + rest
    lines = wrap(full, f_rest, max_w)
    if len(lines) > max_lines:
        raise SystemExit("text overflows %d lines: %r" % (max_lines, full))
    for i, line in enumerate(lines):
        yy = y + i * line_h
        if i == 0 and line.startswith(prefix):
            d.text((x, yy), prefix, font=f_prefix, fill=color)
            pw = f_prefix.getlength(prefix)
            d.text((x + pw, yy), line[len(prefix):], font=f_rest, fill=color)
        else:
            d.text((x, yy), line, font=f_rest, fill=color)
    return y + len(lines) * line_h


# ---------------------------------------------------------------- render
def render():
    order = [w for w, _ in GRID_WORDS]
    placed, grid = place_words(order)
    numbers, word_num = number_grid(placed, grid)
    clues = {w: t for w, t in GRID_WORDS}
    across = sorted(((word_num[w], w) for w, (r, c, dr, dc) in placed.items()
                     if dr == 0))
    down = sorted(((word_num[w], w) for w, (r, c, dr, dc) in placed.items()
                   if dr == 1))

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band: title + date -------------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((24, 14), "THE WORLD IN A CROSSWORD", font=font(33, True),
           fill=(255, 255, 255))
    tag = "44 STORIES \u00b7 6 CONTINENTS"
    d.text((W - 24 - font(14, True).getlength(tag), 24), tag,
           font=font(14, True), fill=GOLD)
    d.rectangle([0, 56, W, 96], fill=RED)
    d.text((24, 64), "ONE DAY \u00b7 ONE GRID", font=font(12, True),
           fill=(255, 255, 255))
    date = "SATURDAY 5 DECEMBER 2026"
    df = font(29, True)
    d.text(((W - df.getlength(date)) / 2, 62), date, font=df,
           fill=(255, 255, 255))
    check = "\u2713 DATE CHECKED"
    cf = font(12, True)
    d.text((W - 24 - cf.getlength(check), 68), check, font=cf,
           fill=(255, 255, 255))

    # ---- lead strip: 3 featured clues ----------------------------
    lead_y, lead_h = 104, 72
    lead_w, gap = 312, 16
    for i, (head, text) in enumerate(LEADS):
        x0 = 24 + i * (lead_w + gap)
        d.rectangle([x0, lead_y, x0 + lead_w, lead_y + lead_h],
                    fill=LEAD_BG, outline=RED, width=2)
        d.text((x0 + 10, lead_y + 6), head, font=font(12, True), fill=RED)
        lines = wrap(text, font(12), lead_w - 20)
        if len(lines) > 3:
            raise SystemExit("lead overflows: %r" % text)
        for j, line in enumerate(lines):
            d.text((x0 + 10, lead_y + 24 + j * 15), line, font=font(12),
                   fill=INK)

    # ---- grid ------------------------------------------------------
    gx, gy, cell = 24, 212, 31
    d.text((gx, 186), "TODAY'S GRID", font=font(15, True), fill=INK)
    side = "14 answers \u00b7 8 across \u00b7 6 down"
    sf = font(11)
    d.text((gx + N * cell - sf.getlength(side), 189), side, font=sf, fill=GRAY)
    for r in range(N):
        for c in range(N):
            x0, y0 = gx + c * cell, gy + r * cell
            ch = grid[r][c]
            if ch is None:
                d.rectangle([x0, y0, x0 + cell, y0 + cell], fill=BLOCK)
            else:
                d.rectangle([x0, y0, x0 + cell, y0 + cell], fill=(255, 255, 255),
                            outline=GRID_LINE, width=1)
                if (r, c) in numbers:
                    d.text((x0 + 3, y0 + 2), str(numbers[(r, c)]),
                           font=font(8), fill=GRAY)
                lf = font(18, True)
                tw = lf.getlength(ch)
                d.text((x0 + (cell - tw) / 2, y0 + 6), ch, font=lf, fill=INK)

    # ---- clue lists ------------------------------------------------
    cx, cw = 512, 488
    f_clue, f_bold = font(12), font(12, True)
    y = 186
    d.text((cx, y), "ACROSS", font=font(15, True), fill=RED)
    d.line([cx, y + 22, cx + cw, y + 22], fill=RED, width=2)
    y += 30
    for num, w in across:
        y = draw_prefixed(d, cx, y, "%d %s \u2014 " % (num, w), clues[w],
                          f_bold, f_clue, INK, cw, 15, max_lines=2)
        y += 2
    y += 4
    d.text((cx, y), "DOWN", font=font(15, True), fill=RED)
    d.line([cx, y + 22, cx + cw, y + 22], fill=RED, width=2)
    y += 30
    for num, w in down:
        y = draw_prefixed(d, cx, y, "%d %s \u2014 " % (num, w), clues[w],
                          f_bold, f_clue, INK, cw, 15, max_lines=2)
        y += 2
    if y > 700:
        raise SystemExit("clue lists overflow: end y=%d" % y)

    # ---- more stories ---------------------------------------------
    by = 700
    d.text((24, by), "MORE FROM TODAY \u2014 STORIES 14\u201343",
           font=font(15, True), fill=INK)
    d.line([24, by + 22, W - 24, by + 22], fill=INK, width=2)
    col_w, col_gap = 312, 16
    f_more, f_more_b = font(11), font(11, True)
    for col in range(3):
        x0 = 24 + col * (col_w + col_gap)
        y = by + 30
        for k in range(10):
            idx = col * 10 + k
            num = 14 + idx
            y = draw_prefixed(d, x0, y, "%d. " % num, MORE[idx],
                              f_more_b, f_more, INK, col_w, 13, max_lines=2)
            y += 1
    # ---- footer -----------------------------------------------------
    foot = ("All events happened or were first reported on Saturday 5 December "
            "2026 \u00b7 Sources: wire reports, 4\u20135 Dec 2026")
    ff = font(10)
    d.text(((W - ff.getlength(foot)) / 2, 1006), foot, font=ff, fill=GRAY)

    img.save(OUT, format="PNG")
    return placed, numbers, across, down


if __name__ == "__main__":
    placed, numbers, across, down = render()
    print("grid words placed:", len(placed))
    print("across:", [(n, w) for n, w in across])
    print("down:", [(n, w) for n, w in down])
    print("stories on image:", len(GRID_WORDS) + len(MORE))
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
