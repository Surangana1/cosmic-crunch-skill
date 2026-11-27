"""Build the 6-slide, 60-second leadership pitch deck:
pitch/cosmic_crunch_leadership_pitch.pptx

- Artwork reuses the approved drawing code in social-posts/generate_posts.py
  (boxes, cards, emblems, planet, QR placeholder) and the approved social
  post images, so the deck matches the website, posts, and storyboard.
- Each slide is defined once as a list of elements and rendered two ways:
  native, editable PowerPoint shapes/text (the deliverable) and a PNG
  preview (pitch/preview/) used to check layout.
- All artwork is original. No official Marvel artwork is used.

Usage: python build_pitch.py   (needs python-pptx and cairosvg)
"""
import html
import importlib.util
from pathlib import Path

import cairosvg
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

HERE = Path(__file__).parent
ROOT = HERE.parent
ASSETS = HERE / "assets"
PREVIEW = HERE / "preview"
OUT = HERE / "cosmic_crunch_leadership_pitch.pptx"

_spec = importlib.util.spec_from_file_location("gp", ROOT / "social-posts" / "generate_posts.py")
gp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gp)
SP, IM, CA, TH = gp.HEROES

SW, SH = 13.333, 7.5          # slide size, inches (16:9)
PX = 144                      # preview pixels per inch

INK, MUTED, GOLD, PINK, VIOLET = "F4F5FF", "B7BBE0", "FFD23F", "FF3D6E", "8F7BFF"
PANEL, PANEL2, DARK = "0B0E2E", "161A4A", "1A1200"
HEAD_FONT, BODY_FONT = "Arial Black", "Arial"
PREVIEW_HEAD = "'Arial Black', 'DejaVu Sans', sans-serif"
PREVIEW_BODY = "Arial, 'DejaVu Sans', sans-serif"

FOOTER = ("Cosmic Crunch x Marvel: Heroes of the Galaxy · Concept pitch · Hypothetical Marvel licensing · "
          "Original illustrations, not official Marvel artwork")


# =============================================================================
# Artwork (rendered once to PNG with the shared drawing code)
# =============================================================================
def render(name, w, h, body, with_bg=False, seed=1):
    gp.W, gp.H = w, h
    bg = gp.background(seed) if with_bg else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'{gp.defs()}{bg}{body}</svg>')
    ASSETS.mkdir(exist_ok=True)
    path = ASSETS / f"{name}.png"
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(path), output_width=w, output_height=h)
    return path


def build_assets():
    a = {}
    a["bg"] = render("background", 1920, 1080, "", with_bg=True, seed=909)

    # Slide 1: planet with the four boxes fanned (same composition as website hero)
    bw = 200
    body = gp.planet(500, 470, 300)
    body += gp.box(500 - 2*bw + 30, 250, bw, SP, -9) + gp.box(500 + bw - 30, 250, bw, TH, 9)
    body += gp.box(500 - bw + 8, 218, bw, IM, -3) + gp.box(500 - 8, 218, bw, CA, 3)
    a["fan"] = render("boxes_fan", 1000, 820, body)

    # Slide 3: boxes in a row
    bw, gap = 260, 40
    body = "".join(gp.box(20 + i*(bw + gap), 20, bw, h) for i, h in enumerate(gp.HEROES))
    a["row"] = render("boxes_row", 20*2 + 4*bw + 3*gap, int(20 + bw/0.7 + 60), body)

    # Slide 3: cards fanned
    cw = 200
    body = "".join(gp.card(30 + i*170, 40 + (16 if i in (0, 3) else 0), cw, h, (-8, -3, 3, 8)[i])
                   for i, h in enumerate(gp.HEROES))
    a["cards"] = render("cards_row", 30 + 3*170 + cw + 40, int(40 + cw/0.7 + 70), body)

    # Slide 5: illustrative website mockup (browser frame + hero section)
    w, h = 1200, 750
    body = (f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="22" fill="#05061a" stroke="#3a3f7a" stroke-width="6"/>'
            f'<rect x="4" y="4" width="{w-8}" height="58" rx="22" fill="#161a4a"/>'
            f'<rect x="4" y="40" width="{w-8}" height="22" fill="#161a4a"/>'
            + "".join(f'<circle cx="{40 + i*28}" cy="33" r="9" fill="{c}"/>' for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]))
            + f'<rect x="150" y="18" width="560" height="30" rx="15" fill="#0b0e2e"/>'
              f'<text x="172" y="39" font-family="{gp.BODY}" font-size="16" fill="#b7bbe0">website/index.html · Heroes of the Galaxy</text>')
    inner = (f'<g transform="translate(0 0)">'
             f'<circle cx="60" cy="106" r="15" fill="url(#orb)"/>'
             f'<text x="86" y="114" font-family="{gp.DISPLAY}" font-size="20" fill="#f4f5ff">COSMIC CRUNCH <tspan fill="#ffd23f">X MARVEL</tspan></text>'
             f'<rect x="960" y="88" width="200" height="38" rx="19" fill="url(#btn)"/>'
             f'<text x="1060" y="113" text-anchor="middle" font-family="{gp.BODY}" font-weight="bold" font-size="15" fill="#1a1200">Get the Collection</text>'
             f'<text x="60" y="260" font-family="{gp.DISPLAY}" font-size="58" fill="#f4f5ff">FOUR HEROES.</text>'
             f'<text x="60" y="330" font-family="{gp.DISPLAY}" font-size="58" fill="#f4f5ff">FOUR BOXES.</text>'
             f'<text x="60" y="398" font-family="{gp.DISPLAY}" font-size="44" fill="url(#headline)">ONE GALACTIC</text>'
             f'<text x="60" y="452" font-family="{gp.DISPLAY}" font-size="44" fill="url(#headline)">ADVENTURE.</text>'
             f'<rect x="60" y="500" width="380" height="58" rx="29" fill="url(#btn)"/>'
             f'<text x="250" y="537" text-anchor="middle" font-family="{gp.BODY}" font-weight="bold" font-size="21" fill="#1a1200">Get the 4-Box Bundle – $21.99</text>'
             f'<text x="60" y="610" font-family="{gp.BODY}" font-size="18" fill="#b7bbe0">$5.99 per box · Collect all four hero cards</text>'
             + gp.planet(880, 440, 190)
             + gp.box(640, 330, 120, SP, -9) + gp.box(880, 330, 120, TH, 9)
             + gp.box(735, 306, 120, IM, -3) + gp.box(785, 306, 120, CA, 3)
             + '</g>')
    gp.W, gp.H = w, h
    stars = gp.background(55).split("<g>", 1)[1].split("</g>", 1)[0]
    body += f'<clipPath id="win"><rect x="10" y="62" width="{w-20}" height="{h-72}" rx="16"/></clipPath>' \
            f'<g clip-path="url(#win)"><rect x="0" y="62" width="{w}" height="{h}" fill="url(#neb1)"/>' \
            f'<g opacity=".7">{stars}</g>{inner}</g>'
    a["web"] = render("website_mockup", w, h, body)

    # Slide 5: phone with the labeled QR placeholder and challenge screen
    w, h = 420, 740
    body = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="52" fill="#0b0e2e" stroke="#3a3f7a" stroke-width="8"/>'
            f'<rect x="28" y="28" width="{w-56}" height="{h-56}" rx="38" fill="#161a4a"/>'
            f'<rect x="{w/2-50}" y="40" width="100" height="12" rx="6" fill="#0b0e2e"/>'
            f'<text x="{w/2}" y="112" text-anchor="middle" font-family="{gp.DISPLAY}" font-size="32" fill="#ffd23f">SUPERHERO</text>'
            f'<text x="{w/2}" y="150" text-anchor="middle" font-family="{gp.DISPLAY}" font-size="32" fill="#f4f5ff">CHALLENGE</text>'
            + gp.qr_placeholder(w/2 - 115, 190, 230)
            + f'<rect x="{w/2-150}" y="448" width="300" height="60" rx="14" fill="#ffd23f"/>'
              f'<text x="{w/2}" y="474" text-anchor="middle" font-family="{gp.BODY}" font-weight="bold" font-size="17" fill="#1a1200">ILLUSTRATIVE PLACEHOLDER</text>'
              f'<text x="{w/2}" y="497" text-anchor="middle" font-family="{gp.BODY}" font-size="16" fill="#1a1200">Not a working QR code</text>'
              f'<text x="{w/2}" y="570" text-anchor="middle" font-family="{gp.DISPLAY}" font-size="22" fill="#ffd23f">COLLECT ALL FOUR</text>')
    for i, hh in enumerate(gp.HEROES):
        x = w/2 - (4*66 + 3*12)/2 + i*78
        body += (f'<rect x="{x}" y="592" width="66" height="66" rx="14" fill="url(#card-{hh["key"]})"/>'
                 f'<use href="#{hh["em"]}" x="{x+11}" y="603" width="44" height="44"/>')
    a["phone"] = render("phone_qr", w, h, body)

    a["post1"] = ROOT / "social-posts" / "post-1-launch-announcement.png"
    a["post2"] = ROOT / "social-posts" / "post-2-collect-all-four.png"
    a["post3"] = ROOT / "social-posts" / "post-3-collectors-experience.png"
    return a


# =============================================================================
# Slide element helpers (positions in inches)
# =============================================================================
def T(x, y, w, h, lines, size=14, color=INK, bold=False, head=False, align="l", anchor="t", spacing=1.12):
    """Text box. `lines` is a list; each line is a str or a list of (text, color) runs."""
    return dict(k="text", x=x, y=y, w=w, h=h, lines=lines, size=size, color=color, bold=bold, head=head,
                align=align, anchor=anchor, spacing=spacing)


def R(x, y, w, h, fill=PANEL, alpha=1.0, radius=0.18, line=None, line_w=1.5):
    return dict(k="rect", x=x, y=y, w=w, h=h, fill=fill, alpha=alpha, radius=radius, line=line, line_w=line_w)


def I(path, x, y, w=None, h=None, native=None):
    """Image; give w or h and the other is derived from the native pixel size."""
    from PIL import Image  # noqa: F401  (python-pptx dependency)
    return dict(k="img", path=Path(path), x=x, y=y, w=w, h=h)


def C(x, y, d, fill=GOLD, text="", color=DARK, size=14):
    return dict(k="circle", x=x, y=y, d=d, fill=fill, text=text, color=color, size=size)


def chrome(n, eyebrow, title_runs):
    els = [
        T(0.6, 0.42, 9, 0.3, [eyebrow], size=12, color=GOLD, bold=True),
        T(0.6, 0.72, 12, 0.8, [title_runs], size=34, head=True),
        T(0.6, 7.06, 11.3, 0.25, [FOOTER], size=9, color="8A8FBD"),
        T(11.9, 7.06, 0.85, 0.25, [f"{n} / 6"], size=9, color="8A8FBD", align="r"),
    ]
    return els


def img_size(path):
    from PIL import Image
    with Image.open(path) as im:
        return im.size


def resolve(el):
    if el["k"] == "img" and (el["w"] is None or el["h"] is None):
        pw, ph = img_size(el["path"])
        if el["w"] is None:
            el["w"] = el["h"] * pw / ph
        else:
            el["h"] = el["w"] * ph / pw
    return el


# =============================================================================
# The six slides
# =============================================================================
def slides(a):
    S = []

    # 1 ── The Big Idea ─────────────────────────────────────────────────────
    s = [
        T(0.6, 0.6, 6.5, 0.3, ["LEADERSHIP PITCH · LIMITED-EDITION LAUNCH"], size=12, color=GOLD, bold=True),
        T(0.6, 1.2, 6.6, 1.5, ["COSMIC CRUNCH", [("x MARVEL", GOLD)]], size=40, head=True, spacing=1.05),
        T(0.6, 2.75, 6.6, 0.5, ["Heroes of the Galaxy"], size=26, bold=True),
        R(0.6, 3.45, 0.9, 0.06, fill=GOLD, radius=0),
        T(0.6, 3.7, 6.6, 1.1, ["Four Heroes. Four Boxes.", [("One Galactic Adventure.", GOLD)]],
          size=24, head=True, spacing=1.15),
        T(0.6, 5.05, 6.4, 0.9, ["A limited-edition cereal collection with character-shaped",
                                "cereal, a collectible card, and a QR superhero challenge."],
          size=15, color=MUTED),
        I(a["fan"], 6.75, 0.95, w=6.2),
        T(0.6, 7.06, 11.3, 0.25, [FOOTER], size=9, color="8A8FBD"),
        T(11.9, 7.06, 0.85, 0.25, ["1 / 6"], size=9, color="8A8FBD", align="r"),
    ]
    S.append(dict(els=s, notes=0))

    # 2 ── The Opportunity ──────────────────────────────────────────────────
    s = chrome(2, "THE OPPORTUNITY", ["Fans, Families, ", ("and Collectors", GOLD)])
    cards = [
        ("PRIMARY", "Kids & teens", ["Pick their favorite hero", "Collect and trade all four"], SP["a"]),
        ("THE BUYERS", "Parents", ["65% weigh their child's pick", "34% consider cost"], IM["b"]),
        ("SECONDARY", "Adult collectors", ["Limited-edition packaging", "A numbered set to complete"], CA["a"]),
    ]
    for i, (tag, name, pts, col) in enumerate(cards):
        x = 0.6 + i * 4.1
        s += [R(x, 1.75, 3.9, 2.45, fill=PANEL, alpha=.85, line="3A3F7A"),
              R(x, 1.75, 3.9, 0.09, fill=col, radius=0),
              T(x + 0.3, 2.0, 3.4, 0.3, [tag], size=11, color=GOLD, bold=True),
              T(x + 0.3, 2.32, 3.4, 0.5, [name], size=22, head=True),
              T(x + 0.3, 3.0, 3.4, 1.0, ["•  " + p for p in pts], size=14, color=MUTED, spacing=1.35)]
    s += [R(0.6, 4.45, 12.1, 2.2, fill=PANEL2, alpha=.85, line="3A3F7A"),
          T(0.95, 4.65, 6, 0.4, ["Why the collectible concept works"], size=16, color=GOLD, bold=True)]
    whys = [("1", "Repeat purchases", "Four boxes to collect,", "not one"),
            ("2", "Built-in sharing", "Fans post and trade", "their collections"),
            ("3", "Proven category", "Marvel has partnered on", "limited-edition cereals before")]
    for i, (n, head, l1, l2) in enumerate(whys):
        x = 0.95 + i * 3.95
        s += [C(x, 5.25, 0.5, text=n, size=16),
              T(x + 0.7, 5.17, 3.1, 0.35, [head], size=15, bold=True),
              T(x + 0.7, 5.52, 3.15, 0.8, [l1, l2], size=12.5, color=MUTED)]
    s += [T(0.6, 6.72, 12, 0.25, ["Sources: University of Michigan C.S. Mott Children's Hospital National Poll (2026); "
                                  "General Mills x Marvel cereal collaborations. See launch-brief.md."],
            size=9, color="8A8FBD")]
    S.append(dict(els=s, notes=1))

    # 3 ── The Product ──────────────────────────────────────────────────────
    s = chrome(3, "THE PRODUCT", ["Four Heroes. ", ("Four Boxes.", GOLD)])
    s += [I(a["row"], 0.45, 1.6, w=7.9),
          I(a["cards"], 1.4, 4.45, h=2.45),
          R(8.75, 1.65, 3.95, 5.2, fill=PANEL, alpha=.85, line="3A3F7A"),
          T(9.1, 1.9, 3.4, 0.4, ["In every box"], size=18, color=GOLD, bold=True)]
    items = [["Character-shaped cereal"], ["1 collectible hero card"], ["QR code to a digital", "superhero challenge"]]
    for i, t in enumerate(items):
        y = 2.5 + i * 0.72
        s += [C(9.1, y, 0.42, text=str(i + 1), size=13), T(9.7, y + 0.02, 2.9, 0.65, t, size=14)]
    s += [R(9.1, 4.75, 3.25, 0.03, fill="3A3F7A", radius=0),
          T(9.1, 4.95, 3.4, 0.4, ["Collect all four cards"], size=16, color=GOLD, bold=True),
          T(9.1, 5.4, 3.4, 1.4, ["#1  Spider-Man", "#2  Iron Man", "#3  Captain America", "#4  Thor"],
            size=14, spacing=1.3)]
    S.append(dict(els=s, notes=2))

    # 4 ── Customer and Pricing ─────────────────────────────────────────────
    s = chrome(4, "CUSTOMER & PRICING", ["Clear Prices. ", ("A Reason to Collect.", GOLD)])
    s += [R(0.6, 1.75, 4.0, 4.75, fill=PANEL, alpha=.88, line="3A3F7A"),
          T(0.9, 2.0, 3.4, 0.35, ["SINGLE HERO BOX"], size=13, color=MUTED, bold=True),
          T(0.9, 2.4, 3.4, 0.9, [[("$5.99", INK)]], size=50, head=True),
          T(0.9, 3.35, 3.4, 0.3, ["per box"], size=13, color=MUTED),
          T(0.9, 3.85, 3.4, 1.3, ["•  Choose any one hero", "•  1 collectible card", "•  QR superhero challenge"],
            size=14, spacing=1.35),
          R(0.9, 5.35, 3.4, 0.85, fill=PANEL2, radius=0.12),
          T(1.05, 5.45, 3.1, 0.7, ["Best for: parents and", "first-time buyers"], size=12.5, color=MUTED, anchor="m")]
    s += [R(4.9, 1.75, 4.4, 4.75, fill="2B1F5A", alpha=.95, line=GOLD, line_w=2.5),
          R(5.85, 1.58, 2.5, 0.36, fill=GOLD, radius=0.18),
          T(5.85, 1.58, 2.5, 0.36, ["COLLECTOR'S PICK"], size=11, color=DARK, bold=True, align="c", anchor="m"),
          T(5.2, 2.1, 3.9, 0.35, ["4-BOX COLLECTOR BUNDLE"], size=13, color=GOLD, bold=True),
          T(5.2, 2.4, 3.9, 0.9, [[("$21.99", GOLD)]], size=50, head=True),
          T(5.2, 3.35, 3.9, 0.3, ["for all four boxes"], size=13, color=MUTED),
          T(5.2, 3.85, 3.9, 1.3, ["•  All four heroes", "•  Complete card set #1–#4", "•  Save $1.97 vs. $23.96"],
            size=14, spacing=1.35),
          R(5.2, 5.35, 3.8, 0.85, fill="1A1440", radius=0.12),
          T(5.35, 5.45, 3.5, 0.7, ["Best for: fans and", "collectors"], size=12.5, color=MUTED, anchor="m")]
    s += [T(9.7, 1.8, 3.1, 0.4, ["Value proposition"], size=17, color=GOLD, bold=True)]
    vals = [("Breakfast + collecting", "+ a digital challenge"),
            ("Kids choose the hero;", "parents see a clear price"),
            ("The bundle completes", "the set for less")]
    for i, (l1, l2) in enumerate(vals):
        y = 2.4 + i * 1.15
        s += [R(9.7, y, 0.07, 0.8, fill=[SP["a"], IM["b"], CA["a"]][i], radius=0),
              T(9.95, y, 2.9, 0.85, [l1, l2], size=14)]
    s += [T(0.6, 6.65, 12, 0.3, ["Proposed launch prices, to be tested with customers before a real launch."],
            size=10, color="8A8FBD")]
    S.append(dict(els=s, notes=3))

    # 5 ── Launch Strategy ──────────────────────────────────────────────────
    s = chrome(5, "LAUNCH STRATEGY", ["One Look Across ", ("Every Touchpoint", GOLD)])
    s += [I(a["web"], 0.6, 1.7, w=3.85)]
    for i, k in enumerate(["post1", "post2", "post3"]):
        s += [I(a[k], 4.7 + i * 2.15, 1.7, w=2.0)]
    s += [I(a["phone"], 11.25, 1.62, h=2.55)]
    labels = [(0.6, 3.85, ["Landing page", "website/index.html"]),
              (4.7, 2.0, ["Post 1", "Launch announcement"]),
              (6.85, 2.0, ["Post 2", "Collect All Four"]),
              (9.0, 2.0, ["Post 3", "Collector's Experience"]),
              (11.0, 1.95, ["QR challenge", "Placeholder shown"])]
    for x, w, (l1, l2) in labels:
        s += [T(x, 4.3, w, 0.55, [[(l1, GOLD)], l2], size=11, color=MUTED, align="c", spacing=1.1)]
    s += [T(0.6, 5.05, 6, 0.35, ["Launch week"], size=16, color=GOLD, bold=True)]
    steps = [("DAY 1", ["Website + bundle live", "Launch post", "30s commercial premieres"]),
             ("DAY 3", ["“Collect All Four” post", "Card-trading prompts"]),
             ("DAY 5", ["“Collector's Experience” post", "QR challenge push"]),
             ("DAYS 1–7", ["Paid social ads", "Track all six metrics daily"])]
    for i, (day, pts) in enumerate(steps):
        x = 0.6 + i * 3.06
        s += [R(x, 5.45, 2.9, 1.35, fill=PANEL, alpha=.88, line="3A3F7A"),
              T(x + 0.22, 5.55, 2.5, 0.3, [day], size=12, color=GOLD, bold=True),
              T(x + 0.22, 5.88, 2.6, 0.85, pts, size=12, spacing=1.2)]
    S.append(dict(els=s, notes=4))

    # 6 ── Success and The Ask ──────────────────────────────────────────────
    s = chrome(6, "SUCCESS & THE ASK", ["How We'll Measure ", ("Success", GOLD)])
    s += [R(0.6, 1.62, 8.25, 0.72, fill=PINK, alpha=.2, line=PINK, radius=0.12),
          T(0.85, 1.62, 7.9, 0.72, [[("PROJECTED TARGETS, NOT GUARANTEED RESULTS", PINK)],
                                    "Based on planning assumptions and industry benchmarks."],
            size=12, bold=True, anchor="m", spacing=1.15)]
    tiles = [("2,813", "Units sold", "boxes in launch week"), ("2.5%", "Website conversion", "orders ÷ sessions"),
             ("2.7%", "Ad click-through rate", "clicks ÷ impressions"), ("3.5%", "Social engagement", "engagements ÷ views"),
             ("563", "QR code scans", "digital challenge"), ("30%", "Bundle share", "of website orders")]
    for i, (v, lab, sub) in enumerate(tiles):
        x, y = 0.6 + (i % 3) * 2.8, 2.5 + (i // 3) * 1.8
        s += [R(x, y, 2.65, 1.6, fill=PANEL, alpha=.88, line="3A3F7A"),
              T(x + 0.25, y + 0.15, 2.2, 0.7, [[(v, GOLD)]], size=30, head=True),
              T(x + 0.25, y + 0.88, 2.3, 0.3, [lab], size=13, bold=True),
              T(x + 0.25, y + 1.18, 2.3, 0.3, [sub], size=11, color=MUTED)]
    s += [T(0.6, 6.15, 8.3, 0.6, ["Assumes 50,000 launch-week website visits (a planning assumption, not historical data).",
                                  "Benchmarks and sources: metrics/launch_week_metrics.xlsx"], size=10, color="8A8FBD")]
    s += [R(9.2, 1.62, 3.5, 5.1, fill="2B1F5A", alpha=.95, line=GOLD, line_w=2.5),
          T(9.5, 1.9, 3.0, 0.5, ["THE ASK"], size=24, head=True, color=GOLD),
          T(9.5, 2.5, 3.0, 0.4, ["Leadership approval for:"], size=13, color=MUTED)]
    asks = [["The Heroes of the", "Galaxy launch"], ["$5.99 box and", "$21.99 bundle"],
            ["Launch-week campaign", "and metrics plan"]]
    for i, t in enumerate(asks):
        y = 3.0 + i * 0.85
        s += [C(9.5, y + 0.05, 0.4, text="✓", size=13), T(10.05, y, 2.55, 0.75, t, size=13.5, bold=True)]
    s += [R(9.5, 5.65, 2.9, 0.03, fill="5B4FA0", radius=0),
          T(9.5, 5.8, 3.0, 0.8, ["Four Heroes. Four Boxes.", [("One Galactic Adventure.", GOLD)]],
            size=12.5, bold=True, spacing=1.2)]
    S.append(dict(els=s, notes=5))
    return S


# =============================================================================
# Script (also placed in each slide's speaker notes)
# =============================================================================
SCRIPT = [
    ("The Big Idea", "0:00–0:08",
     "Meet Cosmic Crunch x Marvel: Heroes of the Galaxy. Four Heroes. Four Boxes. One Galactic Adventure."),
    ("The Opportunity", "0:08–0:19",
     "Kids and teens choose the hero, parents make the purchase, and adult collectors want the full set. "
     "Collectibles give fans a reason to come back for all four."),
    ("The Product", "0:19–0:30",
     "Spider-Man, Iron Man, Captain America, and Thor each get their own box, with character-shaped cereal, "
     "a numbered collectible card, and a QR code to a digital superhero challenge."),
    ("Customer and Pricing", "0:30–0:39",
     "A single box is five ninety-nine. The four-box collector bundle is twenty-one ninety-nine, "
     "completing the set and saving a dollar ninety-seven."),
    ("Launch Strategy", "0:39–0:49",
     "We launch with one consistent look across the website, three Instagram posts, a thirty-second commercial, "
     "and the QR challenge, all in launch week."),
    ("Success and The Ask", "0:49–1:00",
     "We'll track six metrics, including about twenty-eight hundred boxes and a thirty percent bundle share. "
     "These are projections, not guarantees. We're asking for your approval to launch."),
]


# =============================================================================
# Renderers
# =============================================================================
def N(h):
    return h.lstrip("#").upper()


def hex_rgb(h):
    return RGBColor.from_string(N(h))


def set_alpha(fill_fmt, alpha):
    if alpha >= 1:
        return
    clr = fill_fmt._xPr.find(qn("a:solidFill"))[0]
    a = clr.makeelement(qn("a:alpha"), {"val": str(int(alpha * 100000))})
    clr.append(a)


def to_pptx(all_slides, a):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
    blank = prs.slide_layouts[6]
    for idx, sd in enumerate(all_slides):
        sl = prs.slides.add_slide(blank)
        sl.shapes.add_picture(str(a["bg"]), 0, 0, prs.slide_width, prs.slide_height)
        for el in sd["els"]:
            el = resolve(el)
            k = el["k"]
            if k == "img":
                sl.shapes.add_picture(str(el["path"]), Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
            elif k == "rect":
                shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if el["radius"] else MSO_SHAPE.RECTANGLE
                sh = sl.shapes.add_shape(shape_type, Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
                if el["radius"]:
                    sh.adjustments[0] = min(0.5, el["radius"] / min(el["w"], el["h"]))
                sh.fill.solid()
                sh.fill.fore_color.rgb = hex_rgb(el["fill"])
                set_alpha(sh.fill, el["alpha"])
                if el["line"]:
                    sh.line.color.rgb = hex_rgb(el["line"])
                    sh.line.width = Pt(el["line_w"])
                else:
                    sh.line.fill.background()
                sh.shadow.inherit = False
            elif k == "circle":
                sh = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(el["x"]), Inches(el["y"]), Inches(el["d"]), Inches(el["d"]))
                sh.fill.solid()
                sh.fill.fore_color.rgb = hex_rgb(el["fill"])
                sh.line.fill.background()
                sh.shadow.inherit = False
                tf = sh.text_frame
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = tf.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                r = p.add_run()
                r.text = el["text"]
                r.font.size, r.font.bold, r.font.name = Pt(el["size"]), True, BODY_FONT
                r.font.color.rgb = hex_rgb(el["color"])
            elif k == "text":
                tb = sl.shapes.add_textbox(Inches(el["x"]), Inches(el["y"]), Inches(el["w"]), Inches(el["h"]))
                tf = tb.text_frame
                tf.word_wrap = True
                tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE}[el["anchor"]]
                for li, line in enumerate(el["lines"]):
                    p = tf.paragraphs[0] if li == 0 else tf.add_paragraph()
                    p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[el["align"]]
                    p.line_spacing = el["spacing"]
                    runs = [(line, el["color"])] if isinstance(line, str) else [
                        (t, c) if isinstance(t, str) else t for t, c in
                        [(x, el["color"]) if isinstance(x, str) else x for x in line]]
                    for text, col in runs:
                        r = p.add_run()
                        r.text = text
                        r.font.size = Pt(el["size"])
                        r.font.name = HEAD_FONT if el["head"] else BODY_FONT
                        r.font.bold = el["bold"] and not el["head"]
                        r.font.color.rgb = hex_rgb(col)
        title, tc, words = SCRIPT[sd["notes"]]
        sl.notes_slide.notes_text_frame.text = f"[{tc}] {title}\n\n{words}"
    prs.save(OUT)


def to_preview(all_slides, a, n_only=None):
    """Approximate PNG preview of each slide (same element list)."""
    PREVIEW.mkdir(exist_ok=True)
    import base64
    def uri(p):
        return "data:image/png;base64," + base64.b64encode(Path(p).read_bytes()).decode()
    bg = uri(a["bg"])
    for idx, sd in enumerate(all_slides):
        parts = [f'<image href="{bg}" x="0" y="0" width="{SW*PX}" height="{SH*PX}"/>']
        for el in sd["els"]:
            el = resolve(el)
            k = el["k"]
            X, Y = el["x"] * PX, el["y"] * PX
            if k == "img":
                parts.append(f'<image href="{uri(el["path"])}" x="{X}" y="{Y}" width="{el["w"]*PX}" height="{el["h"]*PX}"/>')
            elif k == "rect":
                stroke = f'stroke="#{N(el["line"])}" stroke-width="{el["line_w"]*2}"' if el["line"] else ""
                parts.append(f'<rect x="{X}" y="{Y}" width="{el["w"]*PX}" height="{el["h"]*PX}" rx="{el["radius"]*PX}" '
                             f'fill="#{N(el["fill"])}" fill-opacity="{el["alpha"]}" {stroke}/>')
            elif k == "circle":
                d = el["d"] * PX
                parts.append(f'<circle cx="{X+d/2}" cy="{Y+d/2}" r="{d/2}" fill="#{N(el["fill"])}"/>'
                             f'<text x="{X+d/2}" y="{Y+d/2+el["size"]*2*0.36}" text-anchor="middle" font-family="{PREVIEW_BODY}" '
                             f'font-weight="bold" font-size="{el["size"]*2}" fill="#{N(el["color"])}">{html.escape(el["text"])}</text>')
            elif k == "text":
                fs = el["size"] * 2
                lh = fs * 1.2 * el["spacing"]
                n = len(el["lines"])
                top = Y if el["anchor"] == "t" else Y + (el["h"] * PX - n * lh) / 2
                ax = {"l": X, "c": X + el["w"] * PX / 2, "r": X + el["w"] * PX}[el["align"]]
                anchor = {"l": "start", "c": "middle", "r": "end"}[el["align"]]
                fam = PREVIEW_HEAD if el["head"] else PREVIEW_BODY
                weight = "bold" if (el["bold"] or el["head"]) else "normal"
                for li, line in enumerate(el["lines"]):
                    runs = [(line, el["color"])] if isinstance(line, str) else [
                        (x, el["color"]) if isinstance(x, str) else x for x in line]
                    spans = "".join(f'<tspan fill="#{N(c)}">{html.escape(t)}</tspan>' for t, c in runs)
                    parts.append(f'<text x="{ax}" y="{top + li*lh + fs*0.95}" text-anchor="{anchor}" font-family="{fam}" '
                                 f'font-weight="{weight}" font-size="{fs}">{spans}</text>')
                # debug: box outline when text likely overflows its box width
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW*PX}" height="{SH*PX}">' + "".join(parts) + "</svg>")
        cairosvg.svg2png(bytestring=svg.encode(), write_to=str(PREVIEW / f"slide-{idx+1}.png"),
                         output_width=int(SW * PX / 2), output_height=int(SH * PX / 2))


if __name__ == "__main__":
    assets = build_assets()
    deck = slides(assets)
    to_pptx(deck, assets)
    to_preview(deck, assets)
    print("wrote", OUT)
    print("previews in", PREVIEW)
