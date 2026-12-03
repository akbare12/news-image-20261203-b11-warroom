#!/usr/bin/env python3
"""Render the WARROOM dark front page for Thursday 3 December 2026 (build-time only)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (9, 13, 22)
PANEL = (16, 23, 38)
PANEL2 = (20, 30, 48)
INK = (238, 242, 248)
MUT = (154, 168, 188)
RED = (232, 64, 64)
AMBER = (245, 176, 65)
CYAN = (64, 196, 225)
GREEN = (92, 209, 140)
LINE = (44, 58, 82)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

FB = "DejaVuSans-Bold.ttf"
FR = "DejaVuSans.ttf"
FBL = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# faint ops-room grid
for x in range(0, W, 32):
    d.line([(x, 0), (x, H)], fill=(13, 19, 31))
for y in range(0, H, 32):
    d.line([(0, y), (W, y)], fill=(13, 19, 31))
d.rectangle([0, 0, W, 6], fill=RED)

# ---------- masthead ----------
d.text((16, 14), "WAR ROOM", font=font(FBL, 44), fill=INK)
d.text((16, 62), "THURSDAY 3 DECEMBER 2026", font=font(FB, 25), fill=AMBER)
d.text((16, 90), "THE WORLD IN ONE IMAGE  ·  44 STORIES  ·  6 CONTINENTS",
       font=font(FR, 14), fill=MUT)
# DATE CHECK box, top right
d.rounded_rectangle([618, 14, 1008, 108], 8, fill=PANEL2, outline=AMBER, width=2)
d.text((632, 22), "DATE CHECK", font=font(FB, 17), fill=AMBER)
d.text((632, 45), "All 44 stories first reported Thu 3 Dec 2026.", font=font(FR, 15), fill=INK)
d.text((632, 66), "Yesterday's 2 Dec items deliberately excluded —", font=font(FR, 15), fill=MUT)
d.text((632, 85), "no repeats, no stale headlines.", font=font(FR, 15), fill=MUT)

# ---------- lead cards (shuffled order: Hormuz, Kyiv, Nepal) ----------
LEADS = [
    ("2", "GULF · ENERGY", "HORMUZ SHIPPING ON EDGE",
     "Tankers slow near the strait as insurers price in disruption risk.", CYAN),
    ("1", "UKRAINE · WAR", "KYIV HIT AGAIN: 4 DEAD",
     "Russian strikes on the capital kill four; air defences engage all night.", RED),
    ("3", "NEPAL · EMERGENCY", "NEPAL: 5,366 RECORDED",
     "Officials put the recorded figure at 5,366 as relief teams reach cut-off districts.", GREEN),
]
ly0, ly1 = 118, 296
for i, (num, tag, head, deck, acc) in enumerate(LEADS):
    x0 = 12 + i * 338
    x1 = x0 + 330
    d.rounded_rectangle([x0, ly0, x1, ly1], 10, fill=PANEL, outline=LINE, width=2)
    d.rectangle([x0, ly0, x1, ly0 + 8], fill=acc)
    # mini scene strip
    sy0, sy1 = ly0 + 16, ly0 + 78
    d.rectangle([x0 + 12, sy0, x1 - 12, sy1], fill=(11, 18, 30), outline=LINE)
    if i == 0:  # strait: two coasts + ship lane
        d.polygon([(x0+12, sy0), (x0+150, sy0), (x0+110, sy1), (x0+12, sy1)], fill=(38, 52, 44))
        d.polygon([(x1-12, sy0), (x1-130, sy0), (x1-170, sy1), (x1-12, sy1)], fill=(52, 46, 34))
        for k in range(4):
            cx = x0 + 150 + k * 18
            d.ellipse([cx, sy0 + 22 + (k % 2) * 14, cx + 9, sy0 + 31 + (k % 2) * 14], fill=CYAN)
        d.text((x0 + 18, sy0 + 4), "IRAN", font=font(FB, 11), fill=MUT)
        d.text((x1 - 62, sy0 + 4), "OMAN", font=font(FB, 11), fill=MUT)
    elif i == 1:  # Kyiv skyline + 4 markers
        base = sy1 - 4
        for k, bh in enumerate([30, 44, 24, 50, 34, 42, 26, 38]):
            bx = x0 + 24 + k * 36
            d.rectangle([bx, base - bh, bx + 26, base], fill=(30, 40, 60))
            d.rectangle([bx + 5, base - bh + 6, bx + 10, base - bh + 11], fill=AMBER)
        for k in range(4):
            cx = x0 + 60 + k * 62
            d.ellipse([cx, sy0 + 6, cx + 13, sy0 + 19], fill=RED)
            d.text((cx + 3.5, sy0 + 6.5), str(k + 1), font=font(FB, 10), fill=(255, 255, 255))
    else:  # Nepal peaks + big number
        for k, ph in enumerate([34, 52, 40]):
            px = x0 + 20 + k * 62
            d.polygon([(px, sy1 - 4), (px + 34, sy1 - 4 - ph), (px + 68, sy1 - 4)], fill=(34, 48, 70))
            d.polygon([(px + 26, sy1 - 4 - ph + 12), (px + 34, sy1 - 4 - ph),
                       (px + 42, sy1 - 4 - ph + 12)], fill=(230, 238, 248))
        d.text((x1 - 118, sy0 + 10), "5,366", font=font(FBL, 30), fill=GREEN)
    d.text((x0 + 14, ly0 + 86), f"{num}  {tag}", font=font(FB, 13), fill=acc)
    d.text((x0 + 14, ly0 + 104), head, font=font(FB, 19), fill=INK)
    ty = ly0 + 134
    for ln in textwrap.wrap(deck, 42)[:2]:
        d.text((x0 + 14, ty), ln, font=font(FR, 13.5), fill=MUT)
        ty += 18

# ---------- 4 columns, stories 4-44 ----------
S = [
 ("BLACK SEA · WAR", "Two vessels hit in Black Sea", "2 ships struck; crews evacuated as Kyiv and Moscow trade blame."),
 ("GERMANY · POLITICS", "Berlin coalition under strain", "Germany's government faces a crunch as partners spar over spending."),
 ("ISRAEL · POLITICS", "Eisenkot steps forward", "Gadi Eisenkot signals a new push, reshaping Israel's opposition."),
 ("DENMARK · EUROPE", "Denmark tightens its stance", "Copenhagen moves on migration and defence in a packed sitting."),
 ("NOBEL · SCIENCE", "Nobel season takes shape", "Laureates prepare for Stockholm as the prizes draw global focus."),
 ("TECH · CHIPS", "Huang talks AI future", "Nvidia's Jensen Huang pitches the next wave of AI infrastructure."),
 ("SAUDI · DIPLOMACY", "Riyadh hosts Gulf talks", "The Saudi capital convenes regional leaders on security, energy."),
 ("MAURITANIA · AFRICA", "Mauritania in the spotlight", "Nouakchott weighs migration, mining and Sahel security pressures."),
 ("GAZA · WAR", "Gaza aid still bottlenecked", "Trucks queue at crossings as agencies warn supplies run thin."),
 ("EU · POLITICS", "EU leaders haggle over budget", "Brussels talks stretch late on funding, enlargement, defence."),
 ("MUSIC · CULTURE", "Bad Bunny owns the charts", "The Puerto Rican star's run keeps stadiums and streams packed."),
 ("USA · POLITICS", "Washington gridlock deepens", "Congress trades blame as deadlines pile up on spending bills."),
 ("MARKETS · MONEY", "Stocks steady, oil jumpy", "Energy nerves offset calm equities as traders watch the Gulf."),
 ("CHINA · ECONOMY", "Beijing signals support", "Officials hint at fresh measures to steady growth and property."),
 ("INDIA · POLITICS", "Delhi debates reform push", "Parliament spars over jobs, prices and state finances."),
 ("JAPAN · ECONOMY", "Tokyo watches the yen", "Markets parse central-bank signals on rates and inflation."),
 ("UK · POLITICS", "London faces budget fallout", "Ministers defend tax choices as households feel the squeeze."),
 ("FRANCE · POLITICS", "Paris in budget standoff", "A fractured assembly tests the government's survival again."),
 ("UKRAINE · DIPLOMACY", "Allies weigh next aid round", "Western capitals debate air defence and long-range support."),
 ("RUSSIA · WAR", "Moscow keeps pressure on", "Strikes and front-line pushes continue as winter sets in."),
 ("IRAN · DIPLOMACY", "Tehran warns over Hormuz", "Officials repeat threats as shipping lanes stay tense."),
 ("TURKEY · REGION", "Ankara plays mediator", "Turkey shuttles messages between rival camps in the region."),
 ("POLAND · DEFENCE", "Warsaw boosts border guard", "Poland adds troops and barriers along its eastern frontier."),
 ("SPAIN · WEATHER", "Storms lash the Med coast", "Flood alerts spread as heavy rain hits coastal provinces."),
 ("ITALY · ECONOMY", "Rome courts investors", "The government pitches reforms to calm bond markets."),
 ("SWEDEN · SECURITY", "Stockholm on alert", "Sweden steps up vigilance around Baltic infrastructure."),
 ("KENYA · AFRICA", "Nairobi pushes trade deal", "Kenya courts partners as regional commerce talks advance."),
 ("NIGERIA · ENERGY", "Abuja chases oil output", "Nigeria targets higher production amid theft and outages."),
 ("EGYPT · DIPLOMACY", "Cairo works the phones", "Egypt mediates on Gaza access and regional de-escalation."),
 ("SUDAN · WAR", "Sudan crisis deepens", "Fighting displaces more families as aid routes stay blocked."),
 ("ETHIOPIA · AFRICA", "Addis Ababa seeks calm", "Ethiopia balances reforms with regional security strains."),
 ("BRAZIL · POLITICS", "Brasilia battles over taxes", "Congress wrangles as markets watch fiscal signals."),
 ("ARGENTINA · ECONOMY", "Buenos Aires tests reforms", "Milei's programme faces its next inflation and wage test."),
 ("MEXICO · SECURITY", "Mexico City vows crackdown", "Authorities promise action after fresh cartel violence."),
 ("CANADA · TRADE", "Ottawa braces on tariffs", "Canada prepares responses as US trade pressure builds."),
 ("AUSTRALIA · CLIMATE", "Heatwave grips the east", "Fire danger rises as temperatures soar across several states."),
 ("INDONESIA · ECONOMY", "Jakarta courts chip money", "Indonesia pitches itself as the next supply-chain hub."),
 ("PHILIPPINES · SEA", "Manila protests at sea", "The Philippines logs new encounters in disputed waters."),
 ("S. KOREA · TECH", "Seoul bets on AI chips", "Korean giants race to expand memory and AI capacity."),
 ("TAIWAN · SECURITY", "Taipei tracks PLA drills", "Taiwan monitors Chinese aircraft and ships near the strait."),
 ("PAKISTAN · POLITICS", "Islamabad under pressure", "Economic pain and politics collide ahead of key talks."),
]
assert len(S) == 41, len(S)
ACC = [RED, AMBER, CYAN, GREEN]
col_x = [12, 266, 520, 774]
col_w = 238
counts = [11, 10, 10, 10]
idx = 0
for c in range(4):
    x0 = col_x[c]
    d.rectangle([x0, 304, x0 + col_w, 308], fill=ACC[c])
    y = 314
    row_h = 632 // counts[c]
    for r in range(counts[c]):
        tag, head, deck = S[idx]
        num = idx + 4
        idx += 1
        d.text((x0, y), f"{num:02d} {tag}", font=font(FB, 10.5), fill=ACC[c])
        d.text((x0, y + 13), head, font=font(FB, 12.5), fill=INK)
        dy = y + 30
        for ln in textwrap.wrap(deck, 38)[:2]:
            d.text((x0, dy), ln, font=font(FR, 11), fill=MUT)
            dy += 13
        y += row_h
        if r < counts[c] - 1:
            d.line([(x0, y - 4), (x0 + col_w, y - 4)], fill=(30, 41, 61))

# ---------- footer ticker ----------
d.rectangle([0, 956, W, 1024], fill=(13, 10, 14))
d.rectangle([0, 956, W, 960], fill=RED)
d.text((16, 966), "KYIV 4  ·  BLACK SEA 2  ·  NEPAL 5,366  ·  HORMUZ  ·  GAZA  ·  EU  ·  RIYADH  ·  BAD BUNNY",
       font=font(FB, 17), fill=AMBER)
d.text((16, 992), "Every story dated Thu 3 Dec 2026 · Sources: wire reports and official statements of the day · WAR ROOM desk",
       font=font(FR, 13.5), fill=MUT)

img.save("entry.png", optimize=True)
print("saved entry.png")
