#!/usr/bin/env python3
"""
Generates the Asta black/red SVG kit for the GitHub profile README.
Run:  python build_assets.py   ->  writes ./assets/*.svg and ./assets/cards/*.svg
Edit the PROJECTS / PILLARS lists below, re-run, commit the assets folder.
"""
import os
import math
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
CARDS = os.path.join(ASSETS, "cards")
os.makedirs(CARDS, exist_ok=True)

# ---------- palette ----------
RED = "#0a2cff"
HOT = "#5a78ff"
DEEP = "#3a50f0"
EMBER = "#000f5c"
BG = "#07070a"
PANEL = "#04082b"
INK = "#ffffff"
MUTE = "#b4bdff"
MONO = "'Consolas','SFMono-Regular','Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"

# ---------- angular stroke letters (50 x 100 box) ----------
LETTERS = {
    "T": "M0,5 H50 M25,5 V100",
    "E": "M50,5 H5 V100 H50 M5,52 H42",
    "J": "M10,5 H50 M35,5 V78 L18,98 H2",
    "A": "M0,100 L25,5 L50,100 M10,68 H40",
    "S": "M50,5 H5 V50 H45 V100 H0",
    "M": "M3,100 V5 L25,55 L47,5 V100",
    "H": "M3,5 V100 M47,5 V100 M3,52 H47",
    "N": "M3,100 V5 L47,100 V5",
}


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def svg(w, h, inner, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img">\n<defs>{defs}</defs>\n{inner}\n</svg>\n'
    )


def pts(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)


def star(cx, cy, r, rot=0, pinch=0.12, extra=""):
    """Sharp four-point anti-magic star."""
    k = r * pinch
    p = [(0, -r), (k, -k), (r, 0), (k, k), (0, r), (-k, k), (-r, 0), (-k, -k)]
    p = [(cx + x, cy + y) for x, y in p]
    tf = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<polygon points="{pts(p)}"{tf} {extra}/>'


def star5(cx, cy, r, rot=0, ratio=0.42, extra=""):
    """Sharp five-point star (point facing up)."""
    p = []
    for i in range(10):
        a = math.radians(-90 + 36 * i + rot)
        rr = r if i % 2 == 0 else r * ratio
        p.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return f'<polygon points="{pts(p)}" {extra}/>'


def word(text, x, y, s, stroke, gap, color=RED, extra=""):
    parts, cx = [], x
    for ch in text:
        parts.append(
            f'<g transform="translate({cx:.1f},{y}) scale({s})">'
            f'<path d="{LETTERS[ch]}" stroke-width="{stroke / s:.2f}"/></g>'
        )
        cx += (50 + gap) * s
    return (
        f'<g fill="none" stroke="{color}" stroke-linecap="square" '
        f'stroke-linejoin="miter" stroke-miterlimit="10" {extra}>' + "".join(parts) + "</g>"
    )


COMMON_DEFS = f"""
<linearGradient id="panelG" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#06103f"/><stop offset="1" stop-color="#02030f"/>
</linearGradient>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur stdDeviation="7" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="glowS" x="-30%" y="-30%" width="160%" height="160%">
  <feGaussianBlur stdDeviation="3" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<linearGradient id="fadeR" x1="0" x2="1">
  <stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/>
</linearGradient>
<linearGradient id="fadeBoth" x1="0" x2="1">
  <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{RED}"/>
  <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
</linearGradient>
"""

# ======================================================================
# BANNER
# ======================================================================
# Asta-style demon sigil: long diagonal upper points, long lower point, concave sweeping edges
SPIKES = [(-90, 78), (-45, 108), (0, 48), (45, 40), (90, 120), (135, 40), (180, 48), (225, 108)]


def sigil(cx, cy, scale=1.0, ctrl=22, extra=""):
    n = len(SPIKES)
    tips = []
    for a, L in SPIKES:
        r = math.radians(a)
        tips.append((cx + L * scale * math.cos(r), cy + L * scale * math.sin(r)))
    d = f"M{tips[0][0]:.1f},{tips[0][1]:.1f}"
    for i in range(n):
        a1 = SPIKES[i][0]
        a2 = SPIKES[(i + 1) % n][0]
        if a2 <= a1:
            a2 += 360
        m = math.radians((a1 + a2) / 2)
        c = (cx + ctrl * scale * math.cos(m), cy + ctrl * scale * math.sin(m))
        t = tips[(i + 1) % n]
        d += f" Q{c[0]:.1f},{c[1]:.1f} {t[0]:.1f},{t[1]:.1f}"
    return f'<path d="{d} Z" {extra}/>'


def build_banner(variant="star"):
    W, H = 1280, 460
    defs = COMMON_DEFS + f"""
<radialGradient id="aura" cx="50%" cy="50%" r="50%">
  <stop offset="0" stop-color="{RED}" stop-opacity=".65"/>
  <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="blobTL" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#1a3cff" stop-opacity=".85"/><stop offset="1" stop-color="{DEEP}" stop-opacity=".1"/>
</linearGradient>
<linearGradient id="blobTR" x1="1" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2a4cff" stop-opacity=".9"/><stop offset=".6" stop-color="#0a1fb8" stop-opacity=".55"/><stop offset="1" stop-color="{DEEP}" stop-opacity="0"/>
</linearGradient>
<linearGradient id="blobB" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#0a1fb8" stop-opacity=".95"/><stop offset="1" stop-color="{RED}" stop-opacity=".55"/>
</linearGradient>
<linearGradient id="blobP" x1="0" y1="1" x2="1" y2="0">
  <stop offset="0" stop-color="#0a2cff" stop-opacity=".65"/><stop offset="1" stop-color="#000a80" stop-opacity=".1"/>
</linearGradient>
<linearGradient id="nameG" gradientUnits="userSpaceOnUse" x1="470" y1="0" x2="1190" y2="0">
  <stop offset="0" stop-color="#2a4cff"/><stop offset=".5" stop-color="{RED}"/><stop offset="1" stop-color="#0a2cff"/>
</linearGradient>
<linearGradient id="underG" gradientUnits="userSpaceOnUse" x1="497" y1="0" x2="1190" y2="0">
  <stop offset="0" stop-color="#5a78ff"/><stop offset="1" stop-color="#2a4cff"/>
</linearGradient>
<linearGradient id="scan" x1="0" x2="1">
  <stop offset="0" stop-color="{RED}" stop-opacity="0"/>
  <stop offset=".5" stop-color="{HOT}" stop-opacity=".18"/>
  <stop offset="1" stop-color="{RED}" stop-opacity="0"/>
</linearGradient>
<clipPath id="frame"><rect width="{W}" height="{H}"/></clipPath>
"""
    cx, cy = 250, 228
    plate = [(88, 96), (214, 52), (352, 78), (410, 196), (388, 330), (262, 408), (120, 372), (70, 250)]
    orbs = [(455, 44, 9), (1210, 60, 11), (60, 400, 8)]

    p = ['<g clip-path="url(#frame)">']
    p.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    # angular gradient blobs (Joshith-style corners)
    p.append('<polygon points="0,0 320,0 200,120 0,320" fill="url(#blobTL)"/>')
    p.append('<polygon points="1280,0 880,0 1040,150 1170,270 1280,400" fill="url(#blobTR)"/>')
    p.append('<polygon points="1280,150 1280,460 1010,460 1100,330 1190,250" fill="url(#blobP)"/>')
    p.append('<polygon points="330,460 470,392 640,366 800,380 960,350 1120,372 1280,330 1280,460" fill="url(#blobB)"/>')
    p.append(f'<polyline points="330,460 470,392 640,366 800,380 960,350 1120,372 1280,330" fill="none" stroke="{HOT}" stroke-width="1.5" opacity=".6"/>')
    # emblem plate + aura
    p.append(f'<circle cx="{cx}" cy="{cy}" r="300" fill="url(#aura)"><animate attributeName="opacity" values=".6;1;.6" dur="4s" repeatCount="indefinite"/></circle>')
    p.append(f'<polygon points="{pts(plate)}" fill="#030a45" stroke="#0a1fb8" stroke-width="2"/>')
    p.append(f'<polyline points="{pts(plate[:3])}" fill="none" stroke="{RED}" stroke-width="3" opacity=".8"/>')
    if variant == "star":
        p.append('<g filter="url(#glow)">')
        p.append(sigil(cx, cy, 1.2, ctrl=9, extra=f'fill="{RED}"'))
        p.append("</g>")
        p.append(sigil(cx, cy, 0.5, ctrl=6, extra='fill="#00020f"'))
    else:
        almond = [(112, 228), (178, 176), (250, 156), (322, 176), (388, 228), (322, 280), (250, 300), (178, 280)]
        p.append('<g filter="url(#glow)">')
        p.append(f'<polygon points="{pts(almond)}" fill="#ececf1" stroke="{RED}" stroke-width="4" stroke-linejoin="miter"/>')
        p.append("</g>")
        p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="44" ry="60" fill="{RED}"><animate attributeName="ry" values="60;56;60" dur="3s" repeatCount="indefinite"/></ellipse>')
        p.append(sigil(cx, cy, 0.34, ctrl=16, extra='fill="#07070a"'))
    for i, (ox, oy, r) in enumerate(orbs):
        p.append(
            f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="#000" stroke="{RED}" stroke-width="2.5">'
            f'<animate attributeName="opacity" values="1;.35;1" dur="{3 + i * .8:.1f}s" repeatCount="indefinite"/></circle>'
        )
    # name, one line
    s_, g_ = 0.8, 22
    adv = (50 + g_) * s_
    x2 = 470 + 5 * adv + 44
    p.append(f'<g filter="url(#glow)" opacity=".55">{word("TEJAS", 470, 92, s_, 9, g_, color="url(#nameG)")}{word("MAHAJAN", x2, 92, s_, 9, g_, color="url(#nameG)")}</g>')
    p.append(word("TEJAS", 470, 92, s_, 9, g_, color="url(#nameG)"))
    p.append(word("MAHAJAN", x2, 92, s_, 9, g_, color="url(#nameG)"))
    # underline with leading dots
    p.append(f'<rect x="470" y="193" width="6" height="6" fill="{HOT}"/><rect x="483" y="193" width="6" height="6" fill="{HOT}"/>')
    p.append('<polygon points="497,192 1190,192 1178,200 497,200" fill="url(#underG)"/>')
    # roles, two columns
    roles = [(470, 246, "Data Analyst"), (470, 282, "Predictive Modeller"),
             (830, 246, "BI Dashboard Builder"), (830, 282, "Quant Explorer")]
    for rx, ry, label in roles:
        p.append(star5(rx + 7, ry - 6, 8, extra=f'fill="{RED}"'))
        p.append(f'<text x="{rx + 26}" y="{ry}" font-family="{MONO}" font-size="18" fill="{INK}"><tspan fill="{DEEP}">| </tspan>{escape(label)}</text>')
    p.append(f'<text x="470" y="338" font-family="{MONO}" font-size="14" letter-spacing="4" fill="{HOT}">MBA · BUSINESS ANALYTICS  //  NMIMS BENGALURU</text>')
    p.append(
        f'<rect x="-200" y="-20" width="90" height="{H + 40}" fill="url(#scan)" transform="skewX(-20)">'
        f'<animate attributeName="x" from="-200" to="1500" dur="8s" repeatCount="indefinite"/></rect>'
    )
    p.append("</g>")
    write(os.path.join(ASSETS, "banner.svg" if variant == "star" else "banner-eye.svg"), svg(W, H, "\n".join(p), defs))


# ======================================================================
# PILLARS
# ======================================================================
PILLARS = [
    ("01", "PREDICTIVE", "MODELLING", "Random Forest · ROC / AUC"),
    ("02", "ECONOMETRICS", "", "Panel OLS · Nested F-tests"),
    ("03", "TIME SERIES", "", "ADF · ARIMA · SARIMA"),
    ("04", "TRANSFORMER NLP", "", "DistilBERT · Sentiment"),
    ("05", "BI DASHBOARDS", "", "Power BI · Excel · Tableau"),
]


def clipped(w, h, c):
    return [(0, 0), (w - c, 0), (w, c), (w, h), (c, h), (0, h - c)]


def build_pillars():
    W, H, cw, gap, c = 1280, 170, 236, 25, 28
    parts = [f'<rect width="{W}" height="{H}" fill="none"/>']
    for i, (num, t1, t2, sub) in enumerate(PILLARS):
        x = i * (cw + gap)
        title = f"{t1} {t2}".strip()
        parts.append(f'<g transform="translate({x},0)">')
        parts.append(f'<polygon points="{pts(clipped(cw, H, c))}" fill="url(#panelG)" stroke="#0a1fb8" stroke-width="1.5"/>')
        parts.append(f'<polyline points="{cw - c},0 {cw},{c}" stroke="{RED}" stroke-width="3" fill="none"/>')
        parts.append(f'<polyline points="0,{H - c} {c},{H}" stroke="{RED}" stroke-width="3" fill="none"/>')
        parts.append(f'<rect x="0" y="0" width="5" height="{H - c}" fill="{RED}"/>')
        parts.append(f'<text x="24" y="52" font-family="{MONO}" font-size="30" font-weight="700" fill="{DEEP}">{num}</text>')
        parts.append(star(cw - 52, 30, 11, extra=f'fill="{RED}"'))
        parts.append(
            f'<text x="24" y="100" font-family="{SANS}" font-size="17" font-weight="800" letter-spacing="1.2" fill="{INK}">{escape(title)}</text>'
        )
        parts.append(f'<line x1="24" y1="116" x2="{cw - 60}" y2="116" stroke="{RED}" stroke-width="2" opacity=".6"/>')
        parts.append(f'<text x="24" y="140" font-family="{MONO}" font-size="12" fill="{MUTE}">{escape(sub)}</text>')
        parts.append("</g>")
    write(os.path.join(ASSETS, "pillars.svg"), svg(W, H, "\n".join(parts), COMMON_DEFS))


# ======================================================================
# SECTION HEADERS / DIVIDER / FOOTER
# ======================================================================
HEADERS = [
    ("header-projects", "01", "FEATURED PROJECTS"),
    ("header-arsenal", "02", "SKILL ARSENAL"),
    ("header-stats", "03", "BATTLE STATS"),
    ("header-connect", "04", "CURRENTLY EXPLORING & CONNECT"),
]


def build_headers():
    W, H = 1280, 70
    for name, num, title in HEADERS:
        parts = [
            f'<polygon points="0,6 130,6 106,58 0,58" fill="{RED}"/>',
            f'<text x="20" y="46" font-family="{MONO}" font-size="34" font-weight="800" fill="#ffffff">{num}</text>',
            f'<text x="150" y="44" font-family="{SANS}" font-size="28" font-weight="800" letter-spacing="5" fill="{INK}">{escape(title)}</text>',
            f'<rect x="0" y="62" width="1280" height="2" fill="url(#fadeR)" opacity=".8"/>',
            f'<polygon points="0,60 230,60 218,66 0,66" fill="{RED}"/>',
            star(1255, 34, 12, extra=f'fill="{RED}"'),
        ]
        write(os.path.join(ASSETS, f"{name}.svg"), svg(W, H, "\n".join(parts), COMMON_DEFS))


def build_divider():
    W, H = 1280, 36
    parts = [
        f'<rect x="0" y="17" width="1280" height="2" fill="url(#fadeBoth)"/>',
        f'<polygon points="560,18 600,8 640,18 600,28" fill="none" stroke="{DEEP}" stroke-width="1.5"/>',
        f'<g filter="url(#glowS)">{star(640, 18, 15, extra=f"fill=\"{RED}\"")}</g>',
        f'<polygon points="680,18 720,8 760,18 720,28" fill="none" stroke="{DEEP}" stroke-width="1.5"/>',
        f'<circle cx="640" cy="18" r="3" fill="{BG}"><animate attributeName="r" values="2;4;2" dur="2.5s" repeatCount="indefinite"/></circle>',
    ]
    write(os.path.join(ASSETS, "divider.svg"), svg(W, H, "\n".join(parts), COMMON_DEFS))


def build_footer():
    W, H = 1280, 190
    jag = [(0, 60), (110, 40), (200, 72), (330, 34), (440, 70), (560, 30), (680, 66),
           (800, 28), (920, 68), (1040, 36), (1160, 70), (1280, 42)]
    parts = [
        f'<polygon points="0,190 {pts(jag)} 1280,190" fill="#00041a"/>',
        f'<polyline points="{pts(jag)}" fill="none" stroke="{RED}" stroke-width="2" opacity=".75"/>',
        f'<g filter="url(#glowS)">{star(300, 118, 18, extra=f"fill=\"{RED}\"")}{star(980, 118, 18, extra=f"fill=\"{RED}\"")}</g>',
        f'<text x="640" y="128" text-anchor="middle" font-family="{MONO}" font-size="28" font-weight="800" letter-spacing="9" fill="{INK}">NO MAGIC. JUST MODELS.</text>',
        f'<text x="640" y="162" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="5" fill="{MUTE}">THANKS FOR VISITING  //  TEJAS MAHAJAN</text>',
    ]
    write(os.path.join(ASSETS, "footer.svg"), svg(W, H, "\n".join(parts), COMMON_DEFS))


# ======================================================================
# PROJECT CARDS
# ======================================================================
PROJECTS = [
    ("amazon-review-transformer", "Amazon Review Transformer",
     "Fine-tuned DistilBERT for sentiment analysis", "and text classification on product reviews.",
     "DistilBERT", "FINE-TUNED TRANSFORMER", "PYTHON · PYTORCH · NLP"),
    ("netflix-analytics", "Netflix Customer & Content Analytics",
     "RFM, Market Basket, K-Means and MDS across", "10,000 subscribers and ~99K sessions.",
     "1.51", "TOP MARKET-BASKET LIFT · K=4", "JMP · EXCEL · RFM · CLUSTERING"),
    ("adult-income", "Adult Income Predictive Analytics",
     "Binary income classification using a stratified", "70-15-15 split and Bootstrap Forest.",
     "85.9%", "TEST ACCURACY · 0.913 AUC", "JMP · RANDOM FOREST · ROC/AUC"),
    ("brent-crude", "Brent Crude Oil Price Modelling",
     "64 years of monthly data (1960–2024) with ADF,", "ARIMA and SARIMA(2,1,1) forecasting.",
     "5.14%", "OUT-OF-SAMPLE MAPE", "JMP · ARIMA · SARIMA"),
    ("cyber-dashboard", "Global Cybersecurity Threats Dashboard",
     "Interactive Power BI dashboard covering 3,000", "incidents recorded between 2015 and 2024.",
     "$151.48B", "RECORDED LOSSES", "POWER BI · EXCEL · DATA VIZ"),
    ("spotify-ux", "Spotify UX Drivers Analysis",
     "Survey study (n=100) using Factor Analysis,", "Regression and K-Means user personas.",
     "R² 40.8%", "ENGAGEMENT MODEL · 3 FACTORS", "JMP · FACTOR ANALYSIS · OLS"),
    ("tech-gdp", "Technology & Real GDP Growth",
     "Panel regression (1994–2023) across USA, China", "and Germany on patents, FDI and exports.",
     "R² 0.772", "PANEL OLS · 90 OBSERVATIONS", "ECONOMETRICS · EXCEL"),
    ("crypto-trading", "Crypto Trading Analyzer",
     "Modular Python pipeline on CoinGecko data with", "moving-average and momentum signals.",
     "2 MODES", "LIVE POLLING · BACKTESTING", "PYTHON · PANDAS · REST API"),
    ("wattly", "Wattly Marketplace & SEO Inspector",
     "Clickable mobile marketplace prototype with", "an integrated live SEO/SEM audit tool.",
     "15 SCREENS", "LIVE DEMO AVAILABLE", "HTML/JS · SEO · DIGITAL MARKETING"),
    ("python-automation", "Python Automation Engine",
     "Config-driven text-processing pipeline with a", "CLI runner and real-time folder watcher.",
     "CLI + UI", "STREAMLIT INTERFACE", "PYTHON · STREAMLIT · CLI"),
]


def build_cards():
    W, H, c = 620, 220, 28
    for i, (slug, title, d1, d2, metric, label, tags) in enumerate(PROJECTS, start=1):
        parts = [
            f'<polygon points="{pts(clipped(W, H, c))}" fill="url(#panelG)" stroke="#0a1fb8" stroke-width="1.5"/>',
            f'<rect x="0" y="0" width="6" height="{H - c}" fill="{RED}"/>',
            f'<polyline points="{W - c},0 {W},{c}" stroke="{RED}" stroke-width="3" fill="none"/>',
            f'<polyline points="0,{H - c} {c},{H}" stroke="{RED}" stroke-width="3" fill="none"/>',
            f'<text x="{W - 44}" y="26" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DEEP}">// {i:02d}</text>',
            f'<text x="30" y="48" font-family="{SANS}" font-size="22" font-weight="800" letter-spacing=".5" fill="{INK}">{escape(title)}</text>',
            f'<text x="30" y="80" font-family="{SANS}" font-size="14.5" fill="{MUTE}">{escape(d1)}</text>',
            f'<text x="30" y="102" font-family="{SANS}" font-size="14.5" fill="{MUTE}">{escape(d2)}</text>',
            f'<line x1="30" y1="126" x2="{W - 30}" y2="126" stroke="#0a1a80" stroke-width="1.5"/>',
            f'<g filter="url(#glowS)"><text x="30" y="170" font-family="{MONO}" font-size="38" font-weight="800" fill="#3d5bff">{escape(metric)}</text></g>',
            f'<text x="30" y="195" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{MUTE}">{escape(label)}</text>',
            f'<text x="{W - 30}" y="195" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{DEEP}">{escape(tags)}</text>',
        ]
        write(os.path.join(CARDS, f"card-{i:02d}-{slug}.svg"), svg(W, H, "\n".join(parts), COMMON_DEFS))



# ======================================================================
# SCROLLING TECH STRIP
# ======================================================================
TECH = ["PYTHON", "R", "SQL", "PANDAS", "NUMPY", "SCIKIT-LEARN", "PYTORCH", "TRANSFORMERS",
        "POWER BI", "TABLEAU", "EXCEL", "SPSS", "EVIEWS", "JMP", "GOOGLE ANALYTICS", "STREAMLIT", "GIT", "LINUX"]


def build_tech_strip():
    W, H, tw, th, gap, c = 1280, 90, 168, 54, 14, 14
    step = tw + gap
    def tile(i, name):
        x = i * step
        return (
            f'<g transform="translate({x},18)">'
            f'<polygon points="{pts(clipped(tw, th, c))}" fill="url(#panelG)" stroke="#0a1fb8" stroke-width="1.5"/>'
            f'<polyline points="{tw - c},0 {tw},{c}" stroke="{RED}" stroke-width="2.5" fill="none"/>'
            f'<text x="{tw / 2}" y="{th / 2 + 5}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="2" fill="{INK}">{escape(name)}</text>'
            f'</g>'
        )
    row = "".join(tile(i, n) for i, n in enumerate(TECH))
    total = len(TECH) * step
    inner = (
        f'<clipPath id="strip"><rect width="{W}" height="{H}"/></clipPath>'
        f'<g clip-path="url(#strip)">'
        f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{total} 0" dur="45s" repeatCount="indefinite"/>'
        f'{row}<g transform="translate({total},0)">{row}</g></g>'
        f'<rect width="120" height="{H}" fill="url(#edgeL)"/><rect x="{W - 120}" width="120" height="{H}" fill="url(#edgeR)"/>'
        f'</g>'
    )
    defs = (
        f'<linearGradient id="edgeL" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
        f'<linearGradient id="edgeR" x1="1" x2="0"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
    )
    write(os.path.join(ASSETS, "tech-strip.svg"), svg(W, H, inner, defs))


if __name__ == "__main__":
    build_banner()
    build_banner("eye")
    build_tech_strip()
    build_pillars()
    build_headers()
    build_divider()
    build_footer()
    build_cards()
    print("Assets written to", ASSETS)
