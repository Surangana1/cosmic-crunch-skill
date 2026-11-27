"""Generate the 7-frame, 30-second storyboard for
Cosmic Crunch x Marvel: Heroes of the Galaxy, "The Galaxy Needs Its Heroes".

Reuses the approved drawing code from social-posts/generate_posts.py (hero
palettes, emblems, boxes, cards, planet, QR placeholder) so the commercial
matches the website and Instagram posts exactly. All artwork is original;
no official Marvel artwork is used.

Outputs (in this folder):
  frames/frame-1.svg ... frame-7.svg   editable masters (1280 x 720, 16:9)
  frames/frame-1.png ... frame-7.png   rendered frames (needs cairosvg)
  storyboard.html                       the presentation board

Usage:  python generate_storyboard.py
"""
import html
import importlib.util
import math
from pathlib import Path

HERE = Path(__file__).parent
FRAMES_DIR = HERE / "frames"

# --- load the shared drawing module from social-posts/ ----------------------
_spec = importlib.util.spec_from_file_location("gp", HERE.parent / "social-posts" / "generate_posts.py")
gp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gp)

# 16:9 commercial frame size (the shared background() reads gp.W / gp.H)
W, H = 1280, 720
gp.W, gp.H = W, H

HEROES = gp.HEROES
SP, IM, CA, TH = HEROES
DISPLAY, BODY = gp.DISPLAY, gp.BODY
GOLD, INK, MUTED = gp.GOLD, gp.INK, gp.MUTED
PRICE_SINGLE, PRICE_BUNDLE = gp.PRICE_SINGLE, gp.PRICE_BUNDLE

# --- frame data (the user's approved structure) ------------------------------
FRAMES = [
    dict(n=1, title="The Galaxy", dur=3,
         shot="A dark galaxy with drifting stars and a mysterious glowing planet in the distance.",
         words="Somewhere in the galaxy...",
         camera="Slow push-in toward the planet. Stars drift past in the foreground.",
         sound="Low, atmospheric synth swell."),
    dict(n=2, title="The Arrival", dur=4,
         shot="Four glowing character symbols (web, energy core, star, lightning bolt) streak in and light up one by one in their hero colors.",
         words="Four heroes are about to arrive.",
         camera="Locked-off wide shot. Each symbol flares in on a beat.",
         sound="Four rising hits, one for each symbol."),
    dict(n=3, title="Meet the Heroes", dur=5,
         shot="The four Cosmic Crunch character-themed boxes are revealed side by side in front of the planet, each name lit in turn.",
         words="Spider-Man. Iron Man. Captain America. Thor.",
         camera="Smooth left-to-right dolly across the four boxes.",
         sound="Music builds into the main theme. Voiceover reads each name."),
    dict(n=4, title="What's Inside", dur=4,
         shot="Character-shaped cereal pours from a box into a bowl while a collectible hero card rises out of the box.",
         words="A different adventure in every box.",
         camera="Slow-motion close-up of the cereal pour, then a rack focus to the card.",
         sound="Crunchy pour sound, then a card 'shimmer' effect."),
    dict(n=5, title="The Collection", dur=5,
         shot="All four collectible cards (#1 to #4) line up together, glowing in their hero colors.",
         words="Four heroes. Four cards. One collection.",
         camera="The cards slide in one at a time and lock into a row. Slight push-in.",
         sound="Four card 'snap' sounds on the beat."),
    dict(n=6, title="The Digital Challenge", dur=4,
         shot="A phone scans an illustrative, clearly labeled placeholder QR code on a box, and the screen opens the superhero challenge.",
         words="Scan. Play. Complete your collection.",
         camera="Over-the-shoulder view of the phone. A scan beam sweeps the code, then the view cuts to the screen.",
         sound="Digital scan 'beep' and a UI chime."),
    dict(n=7, title="Final Product Reveal", dur=5,
         shot="All four boxes are displayed dramatically on the glowing planet against the galaxy, with the brand lockup and bundle offer.",
         words=f"Cosmic Crunch x Marvel. Get the 4-Box Bundle for {PRICE_BUNDLE}.",
         camera="Pull back to the hero shot. The end card holds for the final 2 seconds.",
         sound="Theme resolves on a final hit. Voiceover reads the end line."),
]
assert len(FRAMES) == 7 and sum(f["dur"] for f in FRAMES) == 30


# --- frame helpers ------------------------------------------------------------
HALOS = ''.join(
    f'<radialGradient id="halo-{h["key"]}"><stop offset="0" stop-color="{h["card_b"]}" stop-opacity=".9"/>'
    f'<stop offset=".45" stop-color="{h["a"]}" stop-opacity=".55"/><stop offset="1" stop-color="{h["a"]}" stop-opacity="0"/></radialGradient>'
    for h in HEROES) + (f'<radialGradient id="halo-gold"><stop offset="0" stop-color="{GOLD}" stop-opacity=".45"/>'
                        f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>')


def frame_svg(body, seed):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'{gp.defs()}<defs>{HALOS}</defs>{gp.background(seed)}{body}'
            f'<text x="{W-24}" y="{H-18}" text-anchor="end" font-family="{BODY}" font-size="12" fill="#8a8fbd" opacity=".8">'
            f'Storyboard concept · Hypothetical Marvel licensing · Original illustrations</text></svg>')


def subtitle(text, y=H - 78, fs=40, fill=INK):
    """On-screen words as a lower-third title."""
    return (f'<rect x="0" y="{y-66}" width="{W}" height="120" fill="#05061a" opacity=".45"/>'
            f'<text x="{W/2}" y="{y}" text-anchor="middle" font-family="{DISPLAY}" font-size="{fs}" fill="{fill}">{html.escape(text)}</text>')


def glow_emblem(cx, cy, r, hero, halo=1.0):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*2.0*halo}" fill="url(#halo-{hero["key"]})"/>'
            f'<use href="#{hero["em"]}" x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}"/>')


def cereal_piece(cx, cy, r, hero, rot=0):
    """Character-shaped cereal piece: golden puff stamped with the hero's emblem."""
    return (f'<g transform="rotate({rot} {cx} {cy})">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f2a93b" stroke="#c97a16" stroke-width="{r*0.12:.1f}"/>'
            f'<circle cx="{cx - r*0.3}" cy="{cy - r*0.3}" r="{r*0.35}" fill="#fff" opacity=".25"/>'
            f'<use href="#{hero["em"]}" x="{cx - r*0.72}" y="{cy - r*0.72}" width="{r*1.44}" height="{r*1.44}" opacity=".95"/></g>')


# --- the seven frames ---------------------------------------------------------
def f1():
    b = gp.planet(860, 300, 150)
    b += f'<circle cx="860" cy="300" r="240" fill="#8f7bff" opacity=".18" filter="url(#glow)"/>'
    # a few streaking stars for motion
    for x, y, l in [(140, 120, 90), (330, 210, 60), (520, 90, 70), (210, 420, 80)]:
        b += f'<line x1="{x}" y1="{y}" x2="{x+l}" y2="{y+l*0.35}" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>'
    b += subtitle("SOMEWHERE IN THE GALAXY...", fs=42)
    return frame_svg(b, 101)


def f2():
    b = ''
    xs = [W/2 - 390, W/2 - 130, W/2 + 130, W/2 + 390]
    for x, h in zip(xs, HEROES):
        # light streak trailing up-left (arrival motion)
        b += (f'<line x1="{x-150}" y1="{100}" x2="{x-20}" y2="{250}" stroke="{h["card_b"]}" stroke-opacity=".5" '
              f'stroke-width="6" stroke-linecap="round"/>')
        b += glow_emblem(x, 290, 78, h)
    b += subtitle("FOUR HEROES ARE ABOUT TO ARRIVE.", fs=38)
    return frame_svg(b, 202)


def f3():
    b = gp.planet(W/2, 420, 250)
    bw = 190
    xs = [W/2 - 2*bw - 45, W/2 - bw - 15, W/2 + 15, W/2 + bw + 45]
    for x, h in zip(xs, HEROES):
        b += f'<ellipse cx="{x+bw/2}" cy="{90 + bw/0.7 + 8}" rx="{bw*0.45}" ry="14" fill="#000" opacity=".35"/>'
        b += gp.box(x, 82, bw, h)
    b += subtitle("SPIDER-MAN. IRON MAN. CAPTAIN AMERICA. THOR.", fs=34)
    return frame_svg(b, 303)


def f4():
    b = ''
    # pouring box (Iron Man), tilted, top-left
    b += f'<g transform="rotate(112 250 220)">{gp.box(165, 100, 170, IM, tag=False)}</g>'
    # stream of character-shaped cereal falling into the bowl
    pieces = [(410, 225, 17, SP, 10), (440, 262, 16, CA, -20), (425, 300, 18, TH, 30), (455, 330, 17, IM, 0),
              (440, 362, 16, SP, -35)]
    for x, y, r, h, rot in pieces:
        b += cereal_piece(x, y, r, h, rot)
    # bowl with a pile of cereal
    cx, cy = 470, 420
    pile = [(-120, -6, IM), (-80, -22, SP), (-40, -30, TH), (0, -34, CA), (40, -28, IM), (80, -20, SP), (118, -6, TH),
            (-100, 8, CA), (-55, 0, TH), (-10, -6, SP), (35, 0, CA), (78, 6, IM)]
    for dx, dy, h in pile:
        b += cereal_piece(cx + dx, cy + dy, 22, h, dx)
    b += (f'<path d="M{cx-180} {cy+6} H{cx+180} A180 115 0 0 1 {cx-180} {cy+6} Z" fill="url(#bowl)"/>'
          f'<ellipse cx="{cx}" cy="{cy+6}" rx="180" ry="13" fill="#fff" opacity=".6"/>')
    # collectible card rising out with a glow
    b += f'<circle cx="965" cy="300" r="250" fill="url(#halo-iron)"/>'
    b += gp.card(870, 110, 190, IM, 8)
    b += (f'<path d="M915 470 l-8 26 M965 476 v30 M1015 470 l8 26" stroke="{GOLD}" stroke-width="4" stroke-linecap="round" opacity=".8"/>')
    b += subtitle("A DIFFERENT ADVENTURE IN EVERY BOX.", fs=38)
    return frame_svg(b, 404)


def f5():
    b = f'<circle cx="{W/2}" cy="300" r="380" fill="#6a5cff" opacity=".12" filter="url(#glow)"/>'
    cw, gap = 200, 40
    x0 = (W - (4*cw + 3*gap)) / 2
    for i, h in enumerate(HEROES):
        x = x0 + i*(cw + gap)
        y = 62 + (14 if i in (0, 3) else 0)
        b += f'<circle cx="{x+cw/2}" cy="{y+cw/0.7/2}" r="{cw*0.95}" fill="url(#halo-{h["key"]})" opacity=".55"/>'
        b += gp.card(x, y, cw, h)
    b += subtitle("FOUR HEROES. FOUR CARDS. ONE COLLECTION.", fs=36)
    return frame_svg(b, 505)


def f6():
    b = ''
    # box side panel with the placeholder QR code
    b += gp.box(110, 80, 230, CA, rotate=-4, tag=False)
    qx, qy, qs = 400, 175, 130
    b += f'<g filter="url(#shadow)">{gp.qr_placeholder(qx, qy, qs, seed=7)}</g>'
    b += (f'<rect x="{qx+qs/2-122}" y="{qy+qs+22}" width="244" height="44" rx="12" fill="{GOLD}"/>'
          f'<text x="{qx+qs/2}" y="{qy+qs+40}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="13" letter-spacing=".4" fill="#1a1200">ILLUSTRATIVE PLACEHOLDER</text>'
          f'<text x="{qx+qs/2}" y="{qy+qs+58}" text-anchor="middle" font-family="{BODY}" font-size="12.5" fill="#1a1200">Not a working QR code</text>')
    # scan beam from phone to code
    b += (f'<polygon points="715,150 715,440 545,305 545,175" fill="url(#halo-gold)"/>'
          f'<line x1="545" y1="240" x2="712" y2="240" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8" opacity=".85"/>')
    # phone showing the challenge screen
    px, py, pw, ph = 720, 50, 300, 540
    b += (f'<g filter="url(#shadow)" transform="rotate(4 {px+pw/2} {py+ph/2})">'
          f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="42" fill="#0b0e2e" stroke="#3a3f7a" stroke-width="6"/>'
          f'<rect x="{px+14}" y="{py+14}" width="{pw-28}" height="{ph-28}" rx="30" fill="#161a4a"/>'
          f'<rect x="{px+pw/2-42}" y="{py+24}" width="84" height="9" rx="4.5" fill="#0b0e2e"/>'
          f'<text x="{px+pw/2}" y="{py+82}" text-anchor="middle" font-family="{DISPLAY}" font-size="24" fill="{GOLD}">SUPERHERO</text>'
          f'<text x="{px+pw/2}" y="{py+112}" text-anchor="middle" font-family="{DISPLAY}" font-size="24" fill="{INK}">CHALLENGE</text>'
          f'{glow_emblem(px+pw/2, py+210, 62, CA, halo=.9)}'
          f'<rect x="{px+60}" y="{py+305}" width="{pw-120}" height="52" rx="26" fill="url(#btn)"/>'
          f'<text x="{px+pw/2}" y="{py+339}" text-anchor="middle" font-family="{BODY}" font-weight="bold" font-size="22" fill="#1a1200">PLAY</text>'
          f'<text x="{px+pw/2}" y="{py+400}" text-anchor="middle" font-family="{DISPLAY}" font-size="16" fill="{GOLD}">COLLECT ALL FOUR</text>')
    sx = px + pw/2 - (4*48 + 3*10)/2
    for i, h in enumerate(HEROES):
        x = sx + i*58
        b += (f'<rect x="{x}" y="{py+414}" width="48" height="48" rx="11" fill="url(#card-{h["key"]})"/>'
              f'<use href="#{h["em"]}" x="{x+8}" y="{py+422}" width="32" height="32"/>')
    b += '</g>'
    b += subtitle("SCAN. PLAY. COMPLETE YOUR COLLECTION.", fs=36)
    return frame_svg(b, 606)


def f7():
    b = gp.planet(W/2, 470, 230)
    b += f'<circle cx="{W/2}" cy="380" r="420" fill="url(#halo-gold)" opacity=".6"/>'
    # brand lockup
    b += (f'<g transform="translate({W/2 - 250} 34)">'
          f'<circle cx="22" cy="22" r="22" fill="url(#orb)"/>'
          f'<ellipse cx="22" cy="22" rx="32" ry="9" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="2.5" transform="rotate(-20 22 22)"/>'
          f'<text x="64" y="34" font-family="{DISPLAY}" font-size="31" fill="{INK}">COSMIC CRUNCH <tspan fill="{GOLD}">X MARVEL</tspan></text></g>'
          f'<text x="{W/2}" y="116" text-anchor="middle" font-family="{DISPLAY}" font-size="24" fill="url(#headline)">HEROES OF THE GALAXY</text>')
    bw = 150
    y0 = 205
    b += gp.box(W/2 - 2*bw + 22, y0 + 22, bw, SP, -9)
    b += gp.box(W/2 + bw - 22, y0 + 22, bw, TH, 9)
    b += gp.box(W/2 - bw + 6, y0 - 4, bw, IM, -3)
    b += gp.box(W/2 - 6, y0 - 4, bw, CA, 3)
    b += gp.pill(W/2, 548, f"Get the 4-Box Bundle – {PRICE_BUNDLE}", 470, fs=25, h=58)
    b += (f'<text x="{W/2}" y="634" text-anchor="middle" font-family="{BODY}" font-size="20" fill="{MUTED}">'
          f'Single boxes {PRICE_SINGLE} · Limited edition</text>')
    return frame_svg(b, 707)


BUILDERS = [f1, f2, f3, f4, f5, f6, f7]


# --- HTML board ---------------------------------------------------------------
def timecode(sec):
    return f"0:{sec:02d}"


def build_html():
    start = 0
    rows, seg = [], []
    for f in FRAMES:
        end = start + f["dur"]
        f["tc"] = f"{timecode(start)} – {timecode(end)}"
        seg.append(f'<div class="seg s{f["n"]}" style="flex:{f["dur"]}"><b>{f["n"]}</b><span>{f["dur"]}s</span></div>')
        rows.append(f"""
      <article class="frame" id="frame-{f['n']}">
        <div class="shot">
          <img src="frames/frame-{f['n']}.png" alt="Frame {f['n']}: {html.escape(f['title'])}. {html.escape(f['shot'])}" loading="lazy" width="1280" height="720">
          <span class="badge">Frame {f['n']}</span>
          <span class="time">{f['dur']} sec</span>
        </div>
        <div class="info">
          <div class="info-head"><h2>{f['n']}. {html.escape(f['title'])}</h2><span class="tc">{f['tc']}</span></div>
          <dl>
            <dt>Shot</dt><dd>{html.escape(f['shot'])}</dd>
            <dt>On-screen words</dt><dd class="words">“{html.escape(f['words'])}”</dd>
            <dt>Duration</dt><dd>{f['dur']} seconds</dd>
            <dt>Camera &amp; motion</dt><dd>{html.escape(f['camera'])}</dd>
            <dt>Sound</dt><dd>{html.escape(f['sound'])}</dd>
          </dl>
        </div>
      </article>""")
        start = end
    total = start
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>The Galaxy Needs Its Heroes – Storyboard</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Bungee&family=Inter:wght@400;600;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --space-0: #05061a; --ink: #f4f5ff; --muted: #b7bbe0; --accent: #ffd23f; --accent-2: #ff3d6e;
      --line: rgba(255,255,255,0.12); --radius: 18px;
      --display: "Bungee", "Impact", "Arial Black", system-ui, sans-serif;
      --body: "Inter", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0; font-family: var(--body); color: var(--ink); line-height: 1.6;
      background:
        radial-gradient(ellipse at 15% 0%, rgba(120,60,255,.35), transparent 50%),
        radial-gradient(ellipse at 90% 30%, rgba(255,61,110,.18), transparent 45%),
        radial-gradient(ellipse at 50% 100%, rgba(40,140,255,.2), transparent 55%),
        var(--space-0);
      background-attachment: fixed;
    }}
    .wrap {{ max-width: 1180px; margin: 0 auto; padding-inline: clamp(16px, 4vw, 32px); }}
    header {{ padding-block: clamp(40px, 7vw, 80px) 28px; text-align: center; }}
    .eyebrow {{
      display: inline-block; font-weight: 800; font-size: .78rem; letter-spacing: .18em; text-transform: uppercase;
      color: var(--accent); padding: 6px 14px; border: 1px solid rgba(255,210,63,.4); border-radius: 999px;
      background: rgba(255,210,63,.08);
    }}
    h1, h2 {{ font-family: var(--display); font-weight: 400; margin: 0; line-height: 1.1; }}
    h1 {{ font-size: clamp(2rem, 5.5vw, 3.6rem); margin-top: 16px; }}
    h1 .grad {{ background: linear-gradient(90deg, var(--accent), var(--accent-2) 55%, #8f7bff);
      -webkit-background-clip: text; background-clip: text; color: transparent; }}
    .sub {{ color: var(--muted); max-width: 680px; margin: 14px auto 0; font-size: 1.05rem; }}
    .meta {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 12px 28px; margin-top: 24px; color: var(--muted); font-size: .92rem; }}
    .meta b {{ color: var(--ink); font-family: var(--display); font-weight: 400; font-size: 1.3rem; display: block; }}

    .timeline {{ display: flex; gap: 4px; margin: 34px 0 8px; border-radius: 12px; overflow: hidden; }}
    .seg {{ padding: 10px 4px; text-align: center; font-size: .8rem; color: #fff; min-width: 0; }}
    .seg b {{ display: block; font-family: var(--display); font-weight: 400; font-size: 1rem; }}
    .seg span {{ opacity: .85; }}
    .s1 {{ background: #2b1f8a; }} .s2 {{ background: #5b3fd0; }} .s3 {{ background: #d6202f; }}
    .s4 {{ background: #c98a12; }} .s5 {{ background: #1f4fb8; }} .s6 {{ background: #2c3a63; }} .s7 {{ background: linear-gradient(135deg, #ffd23f, #ff9f1c); color: #1a1200; }}
    .ticks {{ display: flex; justify-content: space-between; color: var(--muted); font-size: .78rem; }}

    main {{ display: grid; gap: 28px; padding-block: 36px 60px; }}
    .frame {{
      display: grid; grid-template-columns: 1.35fr 1fr; gap: 0; border-radius: var(--radius); overflow: hidden;
      background: rgba(11,14,46,.78); border: 1px solid var(--line);
    }}
    .shot {{ position: relative; background: #000; }}
    .shot img {{ display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; }}
    .badge, .time {{
      position: absolute; top: 12px; font-weight: 800; font-size: .75rem; letter-spacing: .1em; text-transform: uppercase;
      padding: 5px 11px; border-radius: 999px;
    }}
    .badge {{ left: 12px; background: var(--accent); color: #1a1200; }}
    .time {{ right: 12px; background: rgba(5,6,26,.75); color: var(--ink); border: 1px solid var(--line); }}
    .info {{ padding: clamp(20px, 3vw, 30px); }}
    .info-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 12px; flex-wrap: wrap; margin-bottom: 14px; }}
    .info h2 {{ font-size: 1.3rem; }}
    .tc {{ font-variant-numeric: tabular-nums; color: var(--accent); font-weight: 800; font-size: .9rem; }}
    dl {{ margin: 0; display: grid; gap: 4px; }}
    dt {{ font-size: .72rem; letter-spacing: .14em; text-transform: uppercase; color: var(--accent); font-weight: 800; margin-top: 8px; }}
    dd {{ margin: 0; color: var(--muted); font-size: .95rem; }}
    dd.words {{ color: var(--ink); font-weight: 800; font-size: 1.08rem; }}

    footer {{ border-top: 1px solid var(--line); padding-block: 28px 40px; color: #8a8fbd; font-size: .82rem; text-align: center; }}
    footer p {{ margin: 4px 0; }}

    @media (max-width: 860px) {{
      .frame {{ grid-template-columns: 1fr; }}
      .seg span {{ display: none; }}
    }}
    @media print {{
      body {{ background: #05061a; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
      .frame {{ break-inside: avoid; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <span class="eyebrow">30-Second Commercial · Storyboard</span>
      <h1>The Galaxy Needs <span class="grad">Its Heroes</span></h1>
      <p class="sub">Cosmic Crunch x Marvel: Heroes of the Galaxy. A cinematic space adventure that introduces the four-hero
        cereal collection, the collectible cards, and the QR-code digital superhero challenge.</p>
      <div class="meta">
        <div><b>{len(FRAMES)}</b>Frames</div>
        <div><b>{total}s</b>Total runtime</div>
        <div><b>16:9</b>Format</div>
        <div><b>{PRICE_BUNDLE}</b>4-Box Bundle</div>
      </div>
      <div class="timeline" aria-label="Timeline: seven frames totaling {total} seconds">{''.join(seg)}</div>
      <div class="ticks"><span>0:00</span><span>0:{total}</span></div>
    </header>

    <main>{''.join(rows)}
    </main>

    <footer>
      <p>Cosmic Crunch x Marvel: Heroes of the Galaxy · Four Heroes. Four Boxes. One Galactic Adventure.</p>
      <p>Pricing: {PRICE_SINGLE} per box · 4-Box Bundle {PRICE_BUNDLE}. The QR code shown is an illustrative placeholder.</p>
      <p>© 2026 Cosmic Crunch, a fictional brand created for a product launch challenge. This concept assumes a hypothetical,
        approved licensing agreement with Marvel. Marvel and all character names are trademarks of their respective owners.
        All frames are original illustrations, not official Marvel artwork.</p>
    </footer>
  </div>
</body>
</html>
"""


if __name__ == "__main__":
    try:
        import cairosvg
    except ImportError:
        cairosvg = None
        print("cairosvg not installed: writing SVG only (storyboard.html expects PNGs).")
    FRAMES_DIR.mkdir(exist_ok=True)
    for f, build in zip(FRAMES, BUILDERS):
        s = build()
        (FRAMES_DIR / f"frame-{f['n']}.svg").write_text(s, encoding="utf-8")
        if cairosvg:
            cairosvg.svg2png(bytestring=s.encode(), write_to=str(FRAMES_DIR / f"frame-{f['n']}.png"),
                             output_width=W, output_height=H)
        print(f"wrote frame-{f['n']}  ({f['dur']}s)  {f['title']}")
    (HERE / "storyboard.html").write_text(build_html(), encoding="utf-8")
    print("wrote storyboard.html  total", sum(f["dur"] for f in FRAMES), "seconds")
