"""Generate the three Cosmic Crunch x Marvel: Heroes of the Galaxy Instagram posts.

Each post is written as a 1080 x 1080 SVG (editable master) and, if cairosvg is
installed, exported to PNG for upload.

All artwork is original: CSS/SVG-style boxes, cards, and emblems that match the
approved website (website/index.html). No official Marvel artwork is used.

Usage:  python generate_posts.py
Fonts:  Bungee (display, same as the website) and DejaVu Sans (body).
"""
import random
from pathlib import Path

OUT = Path(__file__).parent
W = H = 1080

DISPLAY = "Bungee, 'Arial Black', Impact, sans-serif"
BODY = "'DejaVu Sans', Inter, Arial, sans-serif"

GOLD, PINK, VIOLET = "#ffd23f", "#ff3d6e", "#8f7bff"
INK, MUTED = "#f4f5ff", "#b7bbe0"

# Approved hero palettes, card numbers, and emblems (see steering-log.md, Entry 1)
HEROES = [
    {"key": "spidey", "name": "SPIDER-MAN", "num": 1, "a": "#d6202f", "b": "#1c3fa8", "card_b": "#1c3fa8", "em": "em-web"},
    {"key": "iron", "name": "IRON MAN", "num": 2, "a": "#b3121c", "b": "#f2b632", "card_b": "#f2b632", "em": "em-core"},
    {"key": "cap", "name": "CAPTAIN AMERICA", "num": 3, "a": "#1f4fb8", "b": "#d8263a", "card_b": "#d8263a", "em": "em-star"},
    {"key": "thor", "name": "THOR", "num": 4, "a": "#2c3a63", "b": "#5b6f9e", "card_b": "#8fd3ff", "em": "em-bolt"},
]

PRICE_SINGLE = "$5.99"
PRICE_BUNDLE = "$21.99"
DISCLAIMER = "Concept post · Hypothetical Marvel licensing · Original illustrations, not official Marvel artwork"


# --------------------------------------------------------------------------- shared defs
def defs():
    grads = []
    for h in HEROES:
        grads.append(f"""
      <linearGradient id="box-{h['key']}" x1="0.3" y1="0" x2="0.7" y2="1">
        <stop offset="0" stop-color="{h['a']}"/><stop offset="0.55" stop-color="{h['a']}"/>
        <stop offset="0.555" stop-color="{h['b']}"/><stop offset="1" stop-color="{h['b']}"/>
      </linearGradient>
      <linearGradient id="card-{h['key']}" x1="0" y1="0" x2="0.6" y2="1">
        <stop offset="0" stop-color="{h['a']}"/><stop offset="1" stop-color="{h['card_b']}"/>
      </linearGradient>""")
    return f"""
  <defs>
    <radialGradient id="neb1" cx="0.15" cy="0.1" r="0.6"><stop offset="0" stop-color="#7840ff" stop-opacity=".45"/><stop offset="1" stop-color="#7840ff" stop-opacity="0"/></radialGradient>
    <radialGradient id="neb2" cx="0.88" cy="0.35" r="0.5"><stop offset="0" stop-color="{PINK}" stop-opacity=".28"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
    <radialGradient id="neb3" cx="0.5" cy="1" r="0.65"><stop offset="0" stop-color="#288cff" stop-opacity=".32"/><stop offset="1" stop-color="#288cff" stop-opacity="0"/></radialGradient>
    <radialGradient id="planet" cx="0.3" cy="0.3" r="0.75"><stop offset="0" stop-color="#6a5cff"/><stop offset="0.55" stop-color="#2b1f8a"/><stop offset="1" stop-color="#0d0a33"/></radialGradient>
    <radialGradient id="orb" cx="0.35" cy="0.3" r="0.7"><stop offset="0" stop-color="#fff6c9"/><stop offset="0.4" stop-color="{GOLD}"/><stop offset="1" stop-color="#e0731b"/></radialGradient>
    <radialGradient id="shine" cx="0.5" cy="0.42" r="0.45"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <radialGradient id="artglow" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient>
    <linearGradient id="headline" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GOLD}"/><stop offset="0.55" stop-color="{PINK}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
    <linearGradient id="btn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD}"/><stop offset="1" stop-color="#ff9f1c"/></linearGradient>
    <linearGradient id="bowl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#d9dcf2"/></linearGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="22" stdDeviation="18" flood-color="#000" flood-opacity=".5"/></filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
    {''.join(grads)}

    <symbol id="em-web" viewBox="0 0 100 100">
      <g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round">
        <circle cx="50" cy="50" r="44" stroke-opacity=".35"/>
        <path d="M50 6V94M6 50H94M19 19L81 81M81 19L19 81"/>
        <path d="M50 22 L70 30 L78 50 L70 70 L50 78 L30 70 L22 50 L30 30 Z"/>
        <path d="M50 36 L60 40 L64 50 L60 60 L50 64 L40 60 L36 50 L40 40 Z"/>
      </g>
    </symbol>
    <symbol id="em-core" viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="44" fill="none" stroke="#ffe7a3" stroke-width="5"/>
      <circle cx="50" cy="50" r="32" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="10 6"/>
      <circle cx="50" cy="50" r="18" fill="#bff4ff"/>
      <circle cx="50" cy="50" r="10" fill="#fff"/>
    </symbol>
    <symbol id="em-star" viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="44" fill="none" stroke="#fff" stroke-width="6"/>
      <circle cx="50" cy="50" r="33" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>
      <path fill="#fff" d="M50 24 L57.6 41.8 L77 43.6 L62.3 56.2 L66.7 75.2 L50 65.2 L33.3 75.2 L37.7 56.2 L23 43.6 L42.4 41.8 Z"/>
    </symbol>
    <symbol id="em-bolt" viewBox="0 0 100 100">
      <circle cx="50" cy="50" r="44" fill="none" stroke="#bfe8ff" stroke-width="4" stroke-opacity=".6"/>
      <path fill="#fff" stroke="#bfe8ff" stroke-width="2" stroke-linejoin="round" d="M58 8 L26 56 L46 56 L38 92 L74 40 L53 40 Z"/>
    </symbol>
  </defs>"""


def background(seed):
    rnd = random.Random(seed)
    stars = []
    for _ in range(170):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([0.7, 0.9, 1.1, 1.4, 1.9])
        o = rnd.uniform(0.35, 1)
        stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" opacity="{o:.2f}"/>')
    return f"""
  <rect width="{W}" height="{H}" fill="#05061a"/>
  <rect width="{W}" height="{H}" fill="url(#neb1)"/>
  <rect width="{W}" height="{H}" fill="url(#neb2)"/>
  <rect width="{W}" height="{H}" fill="url(#neb3)"/>
  <g>{''.join(stars)}</g>"""


def brand_bar(tag):
    bw = 56 + len(tag) * 12.6
    return f"""
  <g transform="translate(64 62)">
    <circle cx="20" cy="20" r="20" fill="url(#orb)"/>
    <ellipse cx="20" cy="20" rx="29" ry="8" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2.5" transform="rotate(-20 20 20)"/>
    <text x="58" y="31" font-family="{DISPLAY}" font-size="28" fill="{INK}">COSMIC CRUNCH <tspan fill="{GOLD}">X MARVEL</tspan></text>
  </g>
  <g transform="translate({W - 64} 62)">
    <rect x="{-bw}" y="0" width="{bw}" height="42" rx="21" fill="{GOLD}" fill-opacity=".1" stroke="{GOLD}" stroke-opacity=".5"/>
    <text x="{-bw/2}" y="27" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="15" letter-spacing="2.5" fill="{GOLD}">{tag}</text>
  </g>"""


def footer():
    return f"""
  <text x="{W/2}" y="{H - 30}" text-anchor="middle" font-family="{BODY}" font-size="14" fill="#8a8fbd">{DISCLAIMER}</text>"""


def box(x, y, w, h_obj, rotate=0, tag=True):
    """Cereal box: matches the website's .box illustration."""
    hgt = w / 0.7
    k = h_obj["key"]
    s = w / 140  # scale relative to a 140px-wide reference box
    name_fs = 13 if len(h_obj["name"]) > 10 else 15
    tag_svg = ""
    if tag:
        tag_svg = f"""
      <g transform="translate({w*0.12} {hgt*0.33}) rotate(-35)">
        <rect x="{-w*0.4}" y="{-6*s}" width="{w*0.8}" height="{12*s}" fill="{GOLD}"/>
        <text x="0" y="{4*s}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="{8*s}" letter-spacing="{1.2*s}" fill="#1a1200">LIMITED</text>
      </g>"""
    return f"""
  <g transform="translate({x} {y}) rotate({rotate} {w/2} {hgt})" filter="url(#shadow)">
    <clipPath id="clip-{k}-{int(x)}-{int(y)}"><rect width="{w}" height="{hgt}" rx="{10*s}"/></clipPath>
    <g clip-path="url(#clip-{k}-{int(x)}-{int(y)})">
      <rect width="{w}" height="{hgt}" fill="url(#box-{k})"/>
      <rect width="{w}" height="{hgt}" fill="url(#shine)"/>
      <rect x="{w - 10*s}" width="{10*s}" height="{hgt}" fill="#000" fill-opacity=".18"/>
      <rect width="{w}" height="{8*s}" fill="#fff" fill-opacity=".12"/>
      <text x="{w/2}" y="{hgt*0.1}" text-anchor="middle" font-family="{DISPLAY}" font-size="{11.5*s}" fill="{GOLD}">COSMIC CRUNCH</text>
      <text x="{w/2}" y="{hgt*0.1 + 12*s}" text-anchor="middle" font-family="{DISPLAY}" font-size="{7.6*s}" fill="#fff">HEROES OF THE GALAXY</text>
      <use href="#{h_obj['em']}" x="{w*0.24}" y="{hgt*0.2}" width="{w*0.52}" height="{w*0.52}"/>
      <g transform="translate({w*0.66} {hgt*0.66})">
        <circle cx="{8*s}" cy="{2*s}" r="{6*s}" fill="{GOLD}"/><circle cx="{19*s}" cy="{-1*s}" r="{6*s}" fill="#ffb347"/><circle cx="{30*s}" cy="{2*s}" r="{6*s}" fill="{GOLD}"/>
        <path d="M0 {4*s} H{39*s} A{19.5*s} {16*s} 0 0 1 0 {4*s} Z" fill="url(#bowl)"/>
      </g>
      <rect y="{hgt*0.82}" width="{w}" height="{hgt*0.18}" fill="#000" fill-opacity=".32"/>
      <text x="{w/2}" y="{hgt*0.82 + hgt*0.18/2 + name_fs*s*0.38}" text-anchor="middle" font-family="{DISPLAY}" font-size="{name_fs*s}" fill="#fff">{h_obj['name']}</text>{tag_svg}
    </g>
  </g>"""


def card(x, y, w, h_obj, rotate=0, pivot=None):
    """Collectible card: matches the website's .tcard illustration."""
    hgt = w / 0.7
    k = h_obj["key"]
    s = w / 190
    px, py = pivot if pivot else (w / 2, hgt / 2)
    name_fs = 15 if len(h_obj["name"]) > 10 else 19
    return f"""
  <g transform="translate({x} {y}) rotate({rotate} {px} {py})" filter="url(#shadow)">
    <rect width="{w}" height="{hgt}" rx="{14*s}" fill="url(#card-{k})" stroke="#fff" stroke-opacity=".9" stroke-width="{4*s}"/>
    <rect x="{12*s}" y="{12*s}" width="{w - 24*s}" height="{hgt - 64*s}" rx="{8*s}" fill="url(#artglow)" stroke="#fff" stroke-opacity=".3"/>
    <use href="#{h_obj['em']}" x="{w*0.225}" y="{(hgt - 52*s)/2 - w*0.275 + 6*s}" width="{w*0.55}" height="{w*0.55}"/>
    <rect x="{w - 62*s}" y="{20*s}" width="{44*s}" height="{22*s}" rx="{6*s}" fill="#000" fill-opacity=".45"/>
    <text x="{w - 40*s}" y="{36*s}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="{13*s}" fill="#fff">{h_obj['num']}/4</text>
    <text x="{w/2}" y="{hgt - 22*s}" text-anchor="middle" font-family="{DISPLAY}" font-size="{name_fs*s}" fill="#fff">{h_obj['name']}</text>
  </g>"""


def planet(cx, cy, r):
    return f"""
  <circle cx="{cx}" cy="{cy}" r="{r*1.05}" fill="#6a5cff" opacity=".45" filter="url(#glow)"/>
  <circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#planet)"/>
  <ellipse cx="{cx}" cy="{cy}" rx="{r*1.36}" ry="{r*0.25}" fill="none" stroke="{GOLD}" stroke-opacity=".55" stroke-width="4" transform="rotate(-14 {cx} {cy})"/>"""


def pill(cx, y, text, w, fill="url(#btn)", color="#1a1200", fs=24, h=64):
    return f"""
  <rect x="{cx - w/2}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"/>
  <text x="{cx}" y="{y + h/2 + fs*0.36}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="{fs}" fill="{color}">{text}</text>"""


def svg(body, seed):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs()}{background(seed)}{body}
</svg>
"""


# --------------------------------------------------------------------------- post 1
def post_launch():
    sp, im, ca, th = HEROES
    bw = 178
    body = brand_bar("NOW LANDING")
    body += f"""
  <text x="{W/2}" y="232" text-anchor="middle" font-family="{DISPLAY}" font-size="84" fill="{INK}">FOUR HEROES.</text>
  <text x="{W/2}" y="328" text-anchor="middle" font-family="{DISPLAY}" font-size="84" fill="{INK}">FOUR BOXES.</text>
  <text x="{W/2}" y="424" text-anchor="middle" font-family="{DISPLAY}" font-size="66" fill="url(#headline)">ONE GALACTIC ADVENTURE.</text>"""
    body += planet(W / 2, 700, 230)
    # four boxes fanned like the website hero
    y0 = 560
    body += box(W/2 - 2*bw + 26, y0 + 24, bw, sp, -9)
    body += box(W/2 + bw - 26, y0 + 24, bw, th, 9)
    body += box(W/2 - bw + 8, y0 - 4, bw, im, -3)
    body += box(W/2 - 8, y0 - 4, bw, ca, 3)
    body += f"""
  <text x="{W/2}" y="482" text-anchor="middle" font-family="{BODY}" font-size="24" fill="{MUTED}">Spider-Man · Iron Man · Captain America · Thor</text>"""
    body += pill(W/2, 948, f"{PRICE_SINGLE} per box  ·  4-Box Bundle {PRICE_BUNDLE}", 600, fs=24, h=62)
    body += footer()
    return svg(body, 11)


# --------------------------------------------------------------------------- post 2
def post_collect():
    body = brand_bar("COLLECT ALL FOUR")
    body += f"""
  <text x="{W/2}" y="226" text-anchor="middle" font-family="{DISPLAY}" font-size="100" fill="url(#headline)">COLLECT</text>
  <text x="{W/2}" y="330" text-anchor="middle" font-family="{DISPLAY}" font-size="100" fill="{INK}">ALL FOUR</text>
  <text x="{W/2}" y="388" text-anchor="middle" font-family="{BODY}" font-size="27" fill="{MUTED}">One collectible hero card in every box. Find #1 to #4.</text>"""
    cw, gap = 218, 26
    x0 = (W - (4*cw + 3*gap)) / 2
    for i, h in enumerate(HEROES):
        x = x0 + i*(cw + gap)
        y = 470 + (18 if i in (0, 3) else 0)
        body += f'<rect x="{x - 6}" y="{y - 6}" width="{cw + 12}" height="{cw/0.7 + 12}" rx="20" fill="{h["a"]}" opacity=".35" filter="url(#glow)"/>'
        body += card(x, y, cw, h)
        body += f"""
  <text x="{x + cw/2}" y="{y + cw/0.7 + 44}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="19" fill="{GOLD}">CARD #{h['num']}</text>"""
    body += pill(W/2, 948, f"Get the 4-Box Bundle – {PRICE_BUNDLE}", 520, fs=24, h=62)
    body += footer()
    return svg(body, 22)


# --------------------------------------------------------------------------- post 3
def qr_placeholder(x, y, size, seed=7):
    """Decorative QR-style pattern. Not scannable; placeholder for the real code."""
    n = 21
    c = size / n
    rnd = random.Random(seed)
    cells = []
    def finder(cx, cy):
        return (f'<rect x="{x+cx*c}" y="{y+cy*c}" width="{7*c}" height="{7*c}" fill="#0b0e2e"/>'
                f'<rect x="{x+(cx+1)*c}" y="{y+(cy+1)*c}" width="{5*c}" height="{5*c}" fill="#fff"/>'
                f'<rect x="{x+(cx+2)*c}" y="{y+(cy+2)*c}" width="{3*c}" height="{3*c}" fill="#0b0e2e"/>')
    for i in range(n):
        for j in range(n):
            in_finder = (i < 8 and j < 8) or (i < 8 and j > n-9) or (i > n-9 and j < 8)
            if not in_finder and rnd.random() < 0.48:
                cells.append(f'<rect x="{x+i*c:.1f}" y="{y+j*c:.1f}" width="{c+0.3:.1f}" height="{c+0.3:.1f}" fill="#0b0e2e"/>')
    return (f'<rect x="{x-c}" y="{y-c}" width="{size+2*c}" height="{size+2*c}" rx="10" fill="#fff"/>'
            + ''.join(cells) + finder(0, 0) + finder(n-7, 0) + finder(0, n-7))


def post_experience():
    sp, im, ca, th = HEROES
    body = brand_bar("THE COLLECTOR'S EXPERIENCE")
    body += f"""
  <text x="64" y="214" font-family="{DISPLAY}" font-size="64" fill="{INK}">OPEN. SCAN.</text>
  <text x="64" y="292" font-family="{DISPLAY}" font-size="64" fill="url(#headline)">COMPLETE THE SET.</text>"""

    # Left: card fan
    cw = 144
    pv = (cw/2, cw/0.7*1.6)
    for i, (h, rot) in enumerate(zip(HEROES, (-11, -4, 4, 11))):
        body += card(110 + i*102, 400 + (14 if i in (0, 3) else 0), cw, h, rot, pv)

    # Right: phone with QR challenge
    px, py, pw, ph = 640, 340, 330, 560
    body += f"""
  <g filter="url(#shadow)">
    <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="44" fill="#0b0e2e" stroke="#3a3f7a" stroke-width="6"/>
    <rect x="{px+16}" y="{py+16}" width="{pw-32}" height="{ph-32}" rx="32" fill="#161a4a"/>
    <rect x="{px+pw/2-45}" y="{py+26}" width="90" height="10" rx="5" fill="#0b0e2e"/>
  </g>
  <text x="{px+pw/2}" y="{py+86}" text-anchor="middle" font-family="{DISPLAY}" font-size="24" fill="{GOLD}">SUPERHERO</text>
  <text x="{px+pw/2}" y="{py+116}" text-anchor="middle" font-family="{DISPLAY}" font-size="24" fill="{INK}">CHALLENGE</text>"""
    body += qr_placeholder(px + pw/2 - 90, py + 140, 180)
    # clear placeholder label so the code is not mistaken for a working one
    body += f"""
  <rect x="{px+pw/2-118}" y="{py+332}" width="236" height="44" rx="12" fill="{GOLD}"/>
  <text x="{px+pw/2}" y="{py+350}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="12" letter-spacing="0.4" fill="#1a1200">ILLUSTRATIVE PLACEHOLDER</text>
  <text x="{px+pw/2}" y="{py+368}" text-anchor="middle" font-family="{BODY}" font-size="12.5" fill="#1a1200">Not a working QR code</text>
  <text x="{px+pw/2}" y="{py+404}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="18" fill="{INK}">Every box has a QR code</text>
  <text x="{px+pw/2}" y="{py+428}" text-anchor="middle" font-family="{BODY}" font-size="16" fill="{MUTED}">for the digital superhero challenge</text>
  <text x="{px+pw/2}" y="{py+468}" text-anchor="middle" font-family="{DISPLAY}" font-size="18" fill="{GOLD}">COLLECT ALL FOUR</text>"""
    # neutral "collect all four" row: every hero shown equally, no progress implied
    sx = px + pw/2 - (4*52 + 3*10)/2
    for i, h in enumerate(HEROES):
        x = sx + i*62
        y = py + 480
        body += f'<rect x="{x}" y="{y}" width="52" height="52" rx="12" fill="url(#card-{h["key"]})"/><use href="#{h["em"]}" x="{x+9}" y="{y+9}" width="34" height="34"/>'

    # steps strip
    steps = [("1", "Open a box", "find your hero card"), ("2", "Scan the code", "play the challenge"), ("3", "Collect #1–#4", "complete the set")]
    for i, (n, t, s) in enumerate(steps):
        x, sy = 70, 730 + i*62
        body += f"""
  <circle cx="{x+20}" cy="{sy}" r="20" fill="{GOLD}"/>
  <text x="{x+20}" y="{sy+8}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="21" fill="#1a1200">{n}</text>
  <text x="{x+56}" y="{sy+8}" font-family="{BODY}" font-size="21" fill="{MUTED}"><tspan font-weight="bold" fill="{INK}">{t}</tspan>  ·  {s}</text>"""
    body += pill(W/2, 948, f"Get the 4-Box Bundle – {PRICE_BUNDLE}", 520, fs=25, h=62)
    body += footer()
    return svg(body, 33)


# --------------------------------------------------------------------------- build
POSTS = {
    "post-1-launch-announcement": post_launch,
    "post-2-collect-all-four": post_collect,
    "post-3-collectors-experience": post_experience,
}

if __name__ == "__main__":
    try:
        import cairosvg
    except ImportError:
        cairosvg = None
        print("cairosvg not installed: writing SVG only.")
    for name, fn in POSTS.items():
        s = fn()
        (OUT / f"{name}.svg").write_text(s, encoding="utf-8")
        if cairosvg:
            cairosvg.svg2png(bytestring=s.encode(), write_to=str(OUT / f"{name}.png"), output_width=W, output_height=H)
        print("wrote", name)
