"""Builds figma/aijm-logo-mockups.svg — brand mockup board in the style of the
supplied references (glow backgrounds, 3D mark, lanyard, office, palette steps,
container, browser, phone). Every element is vector so it stays editable in Figma.
Run: python3 figma/build_mockups.py"""

N = [0]
def uid(p):
    N[0] += 1
    return f"{p}{N[0]}"

NIGHT, NIGHT2, PLUM, CREAM, PAPER = "#120a14", "#1b0f1e", "#2D1A30", "#F7EEDC", "#FFFAF0"
LAV, MAUVE, INK2, YEL, TEAL = "#CEB6D6", "#8D7291", "#6B5270", "#E1E58A", "#9BBEB6"
DISPLAY = "Inter Tight, Inter, sans-serif"
SERIF = "Newsreader, serif"
UI = "Inter, sans-serif"

defs = []

def lin(stops, x1=0, y1=0, x2=0, y2=1):
    i = uid("lg")
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    defs.append(f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>')
    return f"url(#{i})"

def rad(stops, cx=.5, cy=.5, r=.5, fx=None, fy=None):
    i = uid("rg")
    f = f' fx="{fx}" fy="{fy}"' if fx is not None else ""
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    defs.append(f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"{f}>{s}</radialGradient>')
    return f"url(#{i})"

def blur(sd):
    i = uid("bl")
    defs.append(f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{sd}"/></filter>')
    return f"url(#{i})"

def clip(x, y, w, h, r=0):
    i = uid("cp")
    defs.append(f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>')
    return f"url(#{i})"

def T(x, y, s, size, col, w=400, anchor="start", fam=UI, italic=False, ls=0, op=1, name=None):
    st = ' font-style="italic"' if italic else ""
    nm = f' id="{name}"' if name else ""
    return (f'<text{nm} x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{w}" '
            f'font-size="{size}" letter-spacing="{ls}"{st} fill="{col}" fill-opacity="{op}">{s}</text>')

def word(cx, y, size, col=CREAM, accent=LAV, anchor="middle", name="Wordmark"):
    return (f'<text id="{name}" x="{cx}" y="{y}" text-anchor="{anchor}" font-family="{DISPLAY}" font-weight="700" '
            f'font-size="{size}" letter-spacing="{-size*0.03:.2f}" fill="{col}">AI Job '
            f'<tspan font-family="{SERIF}" font-style="italic" font-weight="500" font-size="{size*1.08:.1f}" '
            f'letter-spacing="0" fill="{accent}">Mixer</tspan></text>')

# ---------- the mark ----------
def mark3d(x, y, s, name="Logo mark 3D"):
    """Vinyl with visible thickness, groove sheen and a lit tonearm. 200x200 box."""
    disc_top = rad([(0, "#3b2442", 1), (.55, "#1c1020", 1), (1, "#0d070f", 1)], .42, .38, .62)
    edge = lin([(0, "#2a1730", 1), (1, "#060307", 1)])
    sheen = lin([(0, "#FFFFFF", .42), (.5, "#FFFFFF", .06), (1, "#FFFFFF", 0)], 0, 0, 1, 1)
    label = rad([(0, "#E6D6EC", 1), (.6, LAV, 1), (1, "#9D84A3", 1)], .38, .32, .7)
    pivot = rad([(0, "#FFFFFF", 1), (.6, CREAM, 1), (1, "#bfb3a0", 1)], .35, .3, .7)
    arm = lin([(0, "#FFFFFF", 1), (1, "#cdbfa8", 1)], 0, 0, 1, 1)
    head = lin([(0, "#F1F4A8", 1), (1, "#B9BD5C", 1)], 0, 0, 1, 1)
    grooves = "".join(f'<ellipse cx="86" cy="104" rx="{r}" ry="{r*0.9:.1f}" fill="none" stroke="#FFFFFF" stroke-opacity="{.05 + (i % 2) * .04}" stroke-width="1"/>' for i, r in enumerate(range(78, 40, -6)))
    return (f'<g id="{name}" transform="translate({x} {y}) scale({s/200})">'
            f'<ellipse cx="86" cy="114" rx="86" ry="77" fill="{edge}"/>'  # extrusion
            f'<ellipse cx="86" cy="104" rx="86" ry="77" fill="{disc_top}"/>'
            f'{grooves}'
            f'<path d="M86 104 L16 62 A86 77 0 0 1 70 27.6 Z" fill="{sheen}"/>'
            f'<path d="M86 104 L156 146 A86 77 0 0 1 120 175 Z" fill="#FFFFFF" fill-opacity=".05"/>'
            f'<ellipse cx="86" cy="107" rx="33" ry="29.5" fill="#6b5270"/>'
            f'<ellipse cx="86" cy="104" rx="33" ry="29.5" fill="{label}"/>'
            f'<ellipse cx="86" cy="104" rx="4.5" ry="4" fill="{NIGHT}"/>'
            f'<path d="M171 34 L153 112 L129 132" fill="none" stroke="#7e7466" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" transform="translate(2 4)"/>'
            f'<path d="M171 30 L153 108 L129 128" fill="none" stroke="{arm}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="171" cy="33" r="14" fill="#8a7f70"/><circle cx="171" cy="30" r="14" fill="{pivot}"/>'
            f'<circle cx="171" cy="30" r="5" fill="{PLUM}"/>'
            f'<rect x="114" y="120" width="24" height="14" rx="3" transform="rotate(-40 126 127)" fill="#8f9347"/>'
            f'<rect x="114" y="117" width="24" height="14" rx="3" transform="rotate(-40 126 124)" fill="{head}"/>'
            f'</g>')

def mark_flat(x, y, s, col=CREAM, cut=NIGHT, name="Logo mark mono"):
    """Single-colour mark for reversed / small uses."""
    grooves = "".join(f'<circle cx="86" cy="104" r="{r}" fill="none" stroke="{cut}" stroke-opacity=".35" stroke-width="1.6"/>' for r in range(76, 42, -7))
    return (f'<g id="{name}" transform="translate({x} {y}) scale({s/200})">'
            f'<circle cx="86" cy="104" r="86" fill="{col}"/>{grooves}'
            f'<circle cx="86" cy="104" r="33" fill="{cut}"/><circle cx="86" cy="104" r="5" fill="{col}"/>'
            f'<path d="M171 30 L153 108 L129 128" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="171" cy="30" r="14" fill="{col}"/><circle cx="171" cy="30" r="5" fill="{cut}"/>'
            f'<rect x="114" y="117" width="24" height="14" rx="3" transform="rotate(-40 126 124)" fill="{col}"/></g>')

# ---------- backgrounds ----------
def glow_bg(x, y, w, h, base=NIGHT, blobs=(), name="Background"):
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{base}"/>']
    for (cx, cy, rx, ry, col, op, sd) in blobs:
        g.append(f'<ellipse cx="{x+cx*w}" cy="{y+cy*h}" rx="{rx*w}" ry="{ry*h}" fill="{col}" fill-opacity="{op}" filter="{blur(sd)}"/>')
    return f'<g id="{name}">' + "".join(g) + "</g>"

def tile(name, x, y, w, h, body, r=0):
    return f'<g id="{name}" clip-path="{clip(x, y, w, h, r)}">{body}</g>'

def crop_marks(x, y, w, h, col=CREAM, op=.5):
    m = []
    for (px, py) in [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]:
        m.append(f'<rect x="{px-4}" y="{py-4}" width="8" height="8" fill="{col}" fill-opacity="{op}"/>')
    m.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{col}" stroke-opacity=".25" stroke-dasharray="4 6"/>')
    return '<g id="Crop marks">' + "".join(m) + "</g>"

out = []
W = 2160
S = 720  # grid cell

# ===== 1. HERO (Samsung-style) =====
hero = glow_bg(0, 0, W, 1100, NIGHT, [
    (.62, .30, .30, .55, MAUVE, .85, 90), (.70, .15, .16, .30, LAV, .75, 70),
    (.30, .95, .35, .30, PLUM, 1, 90), (.55, .55, .10, .35, LAV, .35, 60)], "Hero glow")
hero += mark3d(W/2 - 150, 300, 300) + word(W/2, 740, 96) + T(W/2, 820, "All your tracks. One record.", 30, LAV, 400, "middle", SERIF, True)
out.append(tile("01 Hero", 0, 0, W, 1100, hero))

# ===== row: lockups + palette (Samsung) =====
y0 = 1100
dark = glow_bg(0, y0, 1080, 540, NIGHT, [(.5, .5, .22, .30, PLUM, .9, 60)], "bg") + mark3d(470, y0 + 120, 140) + word(540, y0 + 380, 48)
out.append(tile("02 Lockup dark", 0, y0, 1080, 540, dark))
light = f'<rect x="0" y="{y0+540}" width="1080" height="540" fill="{PAPER}"/>' + mark3d(470, y0 + 660, 140) + word(540, y0 + 920, 48, PLUM, INK2)
out.append(tile("03 Lockup light", 0, y0 + 540, 1080, 540, light))
pal = f'<rect x="1080" y="{y0}" width="1080" height="1080" fill="{NIGHT}"/>'
for n, c, x, yy, w, h, tc in [("01", PLUM, 1140, y0 + 80, 280, 920, CREAM), ("02", CREAM, 1440, y0 + 80, 280, 920, PLUM),
                               ("03", LAV, 1740, y0 + 80, 280, 450, PLUM), ("04", MAUVE, 1740, y0 + 550, 280, 450, CREAM)]:
    pal += (f'<g id="Swatch {n}"><rect x="{x}" y="{yy}" width="{w}" height="{h}" rx="18" fill="{c}" stroke="{CREAM}" stroke-opacity=".25"/>'
            + T(x + 22, yy + 40, n, 18, tc, 500) + T(x + 22, yy + h - 26, c.upper(), 16, tc, 500, op=.75) + "</g>")
out.append(tile("04 Palette", 1080, y0, 1080, 1080, pal))

# ===== 3x3 grid (Aestheris) =====
gy = y0 + 1080
def cell(ix, iy):
    return ix * S, gy + iy * S

# (0,0) construction grid
x, y = cell(0, 0)
b = glow_bg(x, y, S, S, "#160c19", [(.5, .5, .5, .5, PLUM, 1, 80)], "bg")
lines = "".join([
    f'<line x1="{x}" y1="{y+410}" x2="{x+S}" y2="{y+410}" stroke="{LAV}" stroke-opacity=".35" stroke-dasharray="6 8"/>',
    f'<line x1="{x}" y1="{y+230}" x2="{x+S}" y2="{y+230}" stroke="{LAV}" stroke-opacity=".35" stroke-dasharray="6 8"/>',
    f'<line x1="{x+250}" y1="{y}" x2="{x+250}" y2="{y+S}" stroke="{LAV}" stroke-opacity=".35" stroke-dasharray="6 8"/>',
    f'<line x1="{x+470}" y1="{y}" x2="{x+470}" y2="{y+S}" stroke="{LAV}" stroke-opacity=".35" stroke-dasharray="6 8"/>',
    f'<circle cx="{x+332}" cy="{y+382}" r="172" fill="none" stroke="{LAV}" stroke-opacity=".45" stroke-dasharray="4 6"/>',
    f'<circle cx="{x+332}" cy="{y+382}" r="66" fill="none" stroke="{LAV}" stroke-opacity=".45" stroke-dasharray="4 6"/>',
    f'<line x1="{x+504}" y1="{y+167}" x2="{x+410}" y2="{y+473}" stroke="{LAV}" stroke-opacity=".45" stroke-dasharray="4 6"/>',
    f'<circle cx="{x+504}" cy="{y+167}" r="34" fill="none" stroke="{LAV}" stroke-opacity=".45" stroke-dasharray="4 6"/>'])
b += f'<g opacity=".55">{mark_flat(x+160, y+174, 400, "#8D7291", "#160c19")}</g>' + lines
b += T(x + 32, y + S - 32, "Construction · 1 unit = groove spacing", 16, LAV, 500, op=.7)
out.append(tile("05 Construction", x, y, S, S, b))

# (1,0) lanyard ID badge
x, y = cell(1, 0)
b = glow_bg(x, y, S, S, "#0f0811", [(.7, .2, .4, .35, MAUVE, .5, 70)], "bg")
strap = lin([(0, MAUVE, 1), (1, PLUM, 1)], 0, 0, 1, 0)
b += f'<path d="M{x+300} {y-10} L{x+330} {y+150} L{x+390} {y+150} L{x+470} {y-10} Z" fill="{strap}"/>'
b += f'<path d="M{x+430} {y-10} L{x+380} {y+150} L{x+410} {y+150} L{x+520} {y-10} Z" fill="#3b2440"/>'
b += f'<rect x="{x+340}" y="{y+140}" width="40" height="46" rx="8" fill="#d9d2c6" stroke="#8f877b"/><circle cx="{x+360}" cy="{y+196}" r="10" fill="none" stroke="#bdb5a8" stroke-width="5"/>'
card = lin([(0, "#3a2342", 1), (1, "#1a0e1d", 1)], 0, 0, 1, 1)
b += f'<g id="Badge" transform="rotate(6 {x+360} {y+420})"><rect x="{x+212}" y="{y+218}" width="296" height="420" rx="22" fill="#0a050b"/><rect x="{x+206}" y="{y+208}" width="296" height="420" rx="22" fill="{card}"/>'
b += f'<rect x="{x+322}" y="{y+226}" width="64" height="12" rx="6" fill="#0a050b"/>'
b += f'<ellipse cx="{x+460}" cy="{y+300}" rx="120" ry="90" fill="{LAV}" fill-opacity=".18" filter="{blur(40)}"/>'
b += T(x + 236, y + 360, "Sne Prasad", 34, CREAM, 700, fam=DISPLAY, ls=-1) + T(x + 236, y + 400, "Alam", 34, CREAM, 700, fam=DISPLAY, ls=-1)
b += T(x + 236, y + 432, "Founder &amp; Strategy Director", 15, LAV, 400, fam=SERIF, italic=True)
b += mark_flat(x + 236, y + 540, 54, CREAM, "#24152a") + word(x + 302, y + 580, 22, CREAM, LAV, "start") + "</g>"
out.append(tile("06 Lanyard badge", x, y, S, S, b))

# (2,0) mark on glow
x, y = cell(2, 0)
b = glow_bg(x, y, S, S, PLUM, [(.5, .95, .7, .35, LAV, .85, 80), (.5, .5, .35, .3, MAUVE, .6, 70)], "bg")
b += mark3d(x + 220, y + 200, 290)
out.append(tile("07 Mark on glow", x, y, S, S, b))

# (0,1) office reception
x, y = cell(0, 1)
wall = lin([(0, "#2a1a2e", 1), (1, "#170d1a", 1)])
floor = lin([(0, "#3a2b3d", 1), (1, "#1a111c", 1)])
b = f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{wall}"/>'
b += f'<polygon points="{x},{y+520} {x+S},{y+470} {x+S},{y+S} {x},{y+S}" fill="{floor}"/>'
b += f'<polygon points="{x},{y+60} {x+S},{y+40} {x+S},{y+52} {x},{y+74}" fill="#FFFFFF" fill-opacity=".05"/>'
for i in range(5):
    b += f'<rect x="{x+330+i*70}" y="{y+70}" width="34" height="6" rx="3" fill="{CREAM}" fill-opacity=".5"/>'
# pillar sign
pil = lin([(0, "#e9e1ef", .22), (1, "#e9e1ef", .08)], 0, 0, 1, 0)
b += f'<rect x="{x+60}" y="{y+90}" width="150" height="460" fill="{pil}" stroke="{CREAM}" stroke-opacity=".25"/>'
b += mark_flat(x + 95, y + 130, 80, CREAM, "#2a1a2e") + mark_flat(x + 95, y + 300, 80, CREAM, "#2a1a2e")
b += T(x + 135, y + 410, "AI JOB MIXER".title(), 15, CREAM, 600, "middle", DISPLAY)
for i in range(4):
    b += f'<rect x="{x+86}" y="{y+440+i*18}" width="{98-(i%2)*20}" height="5" rx="2" fill="{CREAM}" fill-opacity=".35"/>'
# wall screen
b += f'<rect x="{x+400}" y="{y+170}" width="260" height="150" rx="6" fill="#0a050b"/>'
scr = lin([(0, PLUM, 1), (1, MAUVE, 1)], 0, 0, 1, 1)
b += f'<rect x="{x+408}" y="{y+178}" width="244" height="134" rx="3" fill="{scr}"/>' + mark_flat(x + 504, y + 200, 52, CREAM, PLUM) + word(x + 530, y + 285, 16)
# chairs + table
for cx in (330, 450):
    b += f'<rect x="{x+cx}" y="{y+440}" width="90" height="70" rx="10" fill="#3d3140"/><rect x="{x+cx}" y="{y+420}" width="90" height="40" rx="10" fill="#4a3d4e"/><rect x="{x+cx+8}" y="{y+510}" width="6" height="26" fill="#241a27"/><rect x="{x+cx+76}" y="{y+510}" width="6" height="26" fill="#241a27"/>'
b += f'<ellipse cx="{x+250}" cy="{y+600}" rx="80" ry="26" fill="#4a3d4e"/><rect x="{x+170}" y="{y+600}" width="160" height="40" fill="#3d3140"/><ellipse cx="{x+250}" cy="{y+640}" rx="80" ry="26" fill="#2c222f"/>'
b += f'<ellipse cx="{x+520}" cy="{y+180}" rx="200" ry="120" fill="{LAV}" fill-opacity=".10" filter="{blur(60)}"/>'
out.append(tile("08 Office", x, y, S, S, b))

# (1,1) hero card with crop marks
x, y = cell(1, 1)
b = glow_bg(x, y, S, S, NIGHT, [(.35, .45, .35, .45, MAUVE, .7, 70), (.25, .35, .14, .2, LAV, .6, 50)], "bg")
b += crop_marks(x + 150, y + 150, 420, 420)
b += mark3d(x + 250, y + 200, 220) + word(x + 360, y + 520, 46)
b += T(x + 600, y + 205, "®", 14, CREAM, 500, op=.7)
out.append(tile("09 Mark hero", x, y, S, S, b))

# (2,1) palette steps
x, y = cell(2, 1)
b = glow_bg(x, y, S, S, "#160c19", [(.8, .3, .4, .4, PLUM, 1, 70)], "bg")
steps = [(LAV, "CEB6D6", PLUM), (MAUVE, "8D7291", CREAM), (PLUM, "2D1A30", CREAM), ("#1b0f1e", "1B0F1E", LAV)]
for i, (c, hx, tc) in enumerate(steps):
    sx = x + 380 - i * 60; sy = y + 180 + i * 96
    b += f'<path d="M{x+90} {y+360} C {x+200} {y+360}, {sx-120} {sy+38}, {sx} {sy+38}" fill="none" stroke="{LAV}" stroke-opacity=".5" stroke-dasharray="3 5"/>'
    b += f'<g id="Step {hx}"><rect x="{sx}" y="{sy}" width="{x+S-sx+20}" height="76" rx="12" fill="{c}" stroke="{CREAM}" stroke-opacity=".14"/>' + T(sx + 30, sy + 47, hx, 24, tc, 600, fam=DISPLAY) + "</g>"
b += f'<circle cx="{x+90}" cy="{y+360}" r="5" fill="{LAV}"/>'
out.append(tile("10 Palette steps", x, y, S, S, b))

# (0,2) container wall
x, y = cell(0, 2)
b = f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#24152a"/>'
for i in range(0, S, 36):
    rib = lin([(0, "#3a2442", 1), (.5, "#1a0f1e", 1), (1, "#2e1c34", 1)], 0, 0, 1, 0)
    b += f'<rect x="{x+i}" y="{y}" width="36" height="{S}" fill="{rib}"/>'
b += f'<rect x="{x}" y="{y+40}" width="{S}" height="14" fill="#120a14" fill-opacity=".6"/><rect x="{x}" y="{y+S-54}" width="{S}" height="14" fill="#120a14" fill-opacity=".6"/>'
b += f'<g opacity=".92">{mark_flat(x+150, y+150, 420, "#EDE3F0", "#24152a")}</g>'
b += f'<ellipse cx="{x+360}" cy="{y+360}" rx="300" ry="220" fill="{LAV}" fill-opacity=".10" filter="{blur(70)}"/>'
out.append(tile("11 Container", x, y, S, S, b))

# (1,2) browser
x, y = cell(1, 2)
b = glow_bg(x, y, S, S, PLUM, [(.5, .1, .7, .35, MAUVE, .8, 80)], "bg")
b += f'<rect x="{x+80}" y="{y+250}" width="700" height="250" rx="28" fill="#0a050b" fill-opacity=".35"/>'
b += f'<rect x="{x+70}" y="{y+236}" width="700" height="250" rx="28" fill="{PAPER}" stroke="#d9cfc0"/>'
for i, c in enumerate(("#E5604F", "#E8C14E", "#5DBB63")):
    b += f'<circle cx="{x+120+i*44}" cy="{y+290}" r="14" fill="{c}"/>'
b += f'<rect x="{x+290}" y="{y+262}" width="56" height="56" rx="14" fill="{PLUM}"/>' + mark_flat(x + 296, y + 268, 44, CREAM, PLUM)
b += f'<line x1="{x+70}" y1="{y+340}" x2="{x+S}" y2="{y+340}" stroke="#e3d9c9"/>'
b += f'<path d="M{x+132} {y+400} h-30 m12 -12 l-12 12 12 12" fill="none" stroke="{PLUM}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<path d="M{x+170} {y+400} h30 m-12 -12 l12 12 -12 12" fill="none" stroke="{PLUM}" stroke-opacity=".3" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
b += f'<path d="M{x+232} {y+404} l18 -16 18 16 v16 h-36 z" fill="none" stroke="{PLUM}" stroke-width="3" stroke-linejoin="round"/>'
b += f'<rect x="{x+300}" y="{y+376}" width="420" height="48" rx="24" fill="#FFFFFF" stroke="#e3d9c9"/>' + T(x + 326, y + 407, "www.aijobmixer.com", 20, PLUM, 500)
out.append(tile("12 Browser", x, y, S, S, b))

# (2,2) phone with app icon badge
x, y = cell(2, 2)
b = glow_bg(x, y, S, S, "#d9c9de", [(.5, .3, .6, .4, "#F4ECF6", 1, 80)], "bg")
body = lin([(0, "#2b2b2e", 1), (1, "#0b0b0c", 1)], 0, 0, 1, 1)
b += f'<g id="Phone" transform="rotate(-12 {x+360} {y+380})"><rect x="{x+220}" y="{y+90}" width="290" height="580" rx="48" fill="{body}"/>'
scr = lin([(0, "#3b2442", 1), (.6, NIGHT2, 1), (1, NIGHT, 1)])
b += f'<rect x="{x+232}" y="{y+102}" width="266" height="556" rx="38" fill="{scr}"/>'
b += f'<ellipse cx="{x+400}" cy="{y+220}" rx="120" ry="140" fill="{MAUVE}" fill-opacity=".7" filter="{blur(40)}"/>'
b += f'<rect x="{x+322}" y="{y+116}" width="86" height="24" rx="12" fill="#000"/>'
b += mark3d(x + 305, y + 300, 120) + word(x + 365, y + 470, 24)
b += f'<rect x="{x+312}" y="{y+628}" width="106" height="5" rx="3" fill="{CREAM}" fill-opacity=".6"/></g>'
icon_bg = lin([(0, "#3b2442", 1), (1, NIGHT2, 1)], 0, 0, 1, 1)
b += f'<rect x="{x+470}" y="{y+500}" width="170" height="170" rx="40" fill="{icon_bg}"/>' + mark3d(x + 488, y + 516, 136, "App icon mark")
b += f'<circle cx="{x+632}" cy="{y+506}" r="24" fill="{LAV}"/>' + T(x + 632, y + 515, "2", 22, PLUM, 700, "middle")
out.append(tile("13 Phone + app icon", x, y, S, S, b))

# ===== LIGHT MODE row =====
ly = gy + 3 * S
def lt(i):
    return i * S, ly
x, y = lt(0)
b = glow_bg(x, y, S, S, PAPER, [(.5, .9, .7, .35, LAV, .6, 80)], "bg") + mark3d(x + 250, y + 180, 220) + word(x + 360, y + 520, 46, PLUM, INK2)
out.append(tile("14 Light · lockup", x, y, S, S, b))
x, y = lt(1)
b = f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="{CREAM}"/>'
b += f'<g transform="rotate(-7 {x+360} {y+330})"><rect x="{x+176}" y="{y+226}" width="380" height="220" rx="12" fill="#cbbda5"/><rect x="{x+170}" y="{y+216}" width="380" height="220" rx="12" fill="{PLUM}"/>' + mark3d(x + 320, y + 250, 90) + word(x + 360, y + 400, 26) + "</g>"
b += f'<g transform="rotate(6 {x+380} {y+470})"><rect x="{x+196}" y="{y+378}" width="380" height="220" rx="12" fill="#d7ccb6"/><rect x="{x+190}" y="{y+368}" width="380" height="220" rx="12" fill="{PAPER}"/>'
b += T(x + 220, y + 420, "Sne Prasad Alam", 24, PLUM, 700, fam=DISPLAY, ls=-.5) + T(x + 220, y + 448, "Founder &amp; Strategy Director", 15, INK2, 400, fam=SERIF, italic=True)
b += T(x + 220, y + 560, "aijobmixer.com", 15, PLUM, 500) + mark3d(x + 486, y + 386, 64, "Card mark") + "</g>"
out.append(tile("15 Light · business cards", x, y, S, S, b))
x, y = lt(2)
b = f'<rect x="{x}" y="{y}" width="{S}" height="{S}" fill="#EFE8DC"/><rect x="{x}" y="{y+560}" width="{S}" height="160" fill="#E2D8C8"/>'
b += f'<rect x="{x+225}" y="{y+90}" width="270" height="470" rx="8" fill="#3a3a3c"/>'
pa = glow_bg(x + 240, y + 105, 240, 440, NIGHT, [(.5, .3, .6, .4, MAUVE, .9, 40), (.5, .2, .3, .2, LAV, .7, 30)], "Poster glow")
b += tile("Poster art", x + 240, y + 105, 240, 440, pa + mark3d(x + 305, y + 210, 110) + word(x + 360, y + 370, 22) + T(x + 360, y + 520, "Build your record", 14, LAV, 400, "middle", SERIF, True))
b += f'<polygon points="{x+495},{y+90} {x+S},{y+40} {x+S},{y+560} {x+495},{y+560}" fill="#FFFFFF" fill-opacity=".35"/>'
out.append(tile("16 Light · poster", x, y, S, S, b))


# ===== PHOTO SCENES (Unsplash, graded to brand) — drawn over the vector versions =====
import base64
def img64(f):
    return "data:image/jpeg;base64," + base64.b64encode(open("figma/photos/" + f, "rb").read()).decode()
PH = {f: img64(f) for f in ("lightbox.jpg", "card-hand.jpg", "cards.jpg", "lobby.jpg", "container.jpg", "phone-hand.jpg")}
DIM = {"lightbox.jpg": (1600, 2133), "card-hand.jpg": (1600, 1067), "cards.jpg": (1600, 1067), "lobby.jpg": (1600, 900), "container.jpg": (1600, 2400), "phone-hand.jpg": (1600, 1067)}
def photo_tile(name, x, y, f, cx, cy, cw, overlay="", grade=(PLUM, .85, NIGHT, .25), art_blend="normal"):
    k = S / cw; iw, ih = DIM[f]
    gcol, gop, dcol, dop = grade
    body = (f'<image href="{PH[f]}" x="{x - cx*k:.1f}" y="{y - cy*k:.1f}" width="{iw*k:.1f}" height="{ih*k:.1f}" preserveAspectRatio="none"/>'
            f'<rect id="Grade colour" x="{x}" y="{y}" width="{S}" height="{S}" fill="{gcol}" fill-opacity="{gop*.55:.2f}" style="mix-blend-mode:color"/>'
            f'<rect id="Grade tone" x="{x}" y="{y}" width="{S}" height="{S}" fill="{MAUVE}" fill-opacity=".18" style="mix-blend-mode:soft-light"/>'
            f'<rect id="Grade shade" x="{x}" y="{y}" width="{S}" height="{S}" fill="{dcol}" fill-opacity="{dop}"/>'
            f'<g id="Artwork" style="mix-blend-mode:{art_blend}" transform="translate({x - cx*k:.2f} {y - cy*k:.2f}) scale({k:.5f})">{overlay}</g>'
            f'<rect id="Vignette" x="{x}" y="{y}" width="{S}" height="{S}" fill="{rad([(0,NIGHT,0),(.7,NIGHT,0),(1,NIGHT,.28)])}"/>')
    return tile(name, x, y, S, S, body)
def affine(TL, TR, BL, w, h, inner, name="Print"):
    a = (TR[0]-TL[0])/w; b = (TR[1]-TL[1])/w; c = (BL[0]-TL[0])/h; d = (BL[1]-TL[1])/h
    return f'<g id="{name}" transform="matrix({a:.4f} {b:.4f} {c:.4f} {d:.4f} {TL[0]} {TL[1]})">{inner}</g>'

# business card in hand (replaces 06)
x, y = cell(1, 0)
card_face = (f'<rect width="340" height="200" rx="6" fill="{PLUM}" fill-opacity=".55"/>'
             + mark_flat(30, 34, 70, CREAM, "#24152a") + T(30, 150, "Sne Prasad Alam", 20, CREAM, 700, fam=DISPLAY)
             + T(30, 172, "Founder &amp; Strategy Director", 11, LAV, 400, fam=SERIF, italic=True) + word(310, 64, 16, CREAM, LAV, "end")
             + f'<rect width="340" height="200" rx="6" fill="{lin([(0,"#FFFFFF",.16),(.45,"#FFFFFF",0),(1,"#000000",.18)])}"/>')
out.append(photo_tile("06 Card in hand · photo", x, y, "card-hand.jpg", 300, 0, 1067,
                      affine((470, 355), (1200, 245), (525, 770), 340, 200, card_face), (PLUM, .8, NIGHT, .15)))

# lobby sign (replaces 08)
x, y = cell(0, 1)
lob = (f'<ellipse cx="850" cy="420" rx="230" ry="120" fill="{CREAM}" fill-opacity=".10" filter="{blur(30)}"/>'
       + f'<ellipse cx="850" cy="470" rx="120" ry="14" fill="{NIGHT}" fill-opacity=".35" filter="{blur(10)}"/>' + mark3d(778, 300, 150) + word(850, 520, 38, CREAM, LAV))
out.append(photo_tile("08 Lobby sign · photo", x, y, "lobby.jpg", 400, 0, 900, lob, (PLUM, .7, NIGHT, .2)))

# container (replaces 11)
x, y = cell(0, 2)
con = f'<g opacity=".9">{mark_flat(200, 420, 440, "#EFE5F2", "#2a1830")}</g>'
out.append(photo_tile("11 Container · photo", x, y, "container.jpg", 0, 330, 830, con, (PLUM, .9, NIGHT, .2), "screen"))

# phone in hand (replaces 13)
x, y = cell(2, 2)
scr = (f'<rect width="400" height="130" rx="10" fill="{NIGHT2}"/><ellipse cx="300" cy="40" rx="140" ry="60" fill="{MAUVE}" fill-opacity=".8" filter="{blur(20)}"/>'
       + mark3d(150, 20, 90) + word(205, 122, 14))
out.append(photo_tile("13 Phone in hand · photo", x, y, "phone-hand.jpg", 150, 60, 900,
                      affine((262, 305), (985, 568), (300, 425), 400, 130, scr, "Screen"), (PLUM, .75, NIGHT, .1)))

# light row: lightbox poster, card stack, app icon
x, y = lt(0)
pst = (f'<clipPath id="pstc"><rect x="600" y="790" width="400" height="565"/></clipPath><g clip-path="url(#pstc)"><rect x="600" y="790" width="400" height="565" fill="{NIGHT}"/>'
       + f'<ellipse cx="800" cy="930" rx="250" ry="210" fill="{MAUVE}" fill-opacity=".9" filter="{blur(50)}"/>'
       + f'<ellipse cx="820" cy="900" rx="110" ry="90" fill="{LAV}" fill-opacity=".85" filter="{blur(30)}"/>'
       + mark3d(720, 960, 160) + word(800, 1190, 34) + T(800, 1320, "Build your record", 18, LAV, 400, "middle", SERIF, True) + '</g>'
       + f'<rect x="600" y="790" width="400" height="565" fill="none" stroke="{CREAM}" stroke-opacity=".25"/>')
out.append(photo_tile("14 Bus-stop poster · photo", x, y, "lightbox.jpg", 260, 540, 1067, pst, (PLUM, .8, NIGHT, .15)))
x, y = lt(1)
c1 = f'<rect width="340" height="200" fill="{PLUM}"/>' + mark_flat(135, 40, 70, CREAM, PLUM) + word(170, 150, 22)
c2 = (f'<rect width="340" height="200" fill="{PAPER}" fill-opacity=".0"/>' + T(26, 50, "Sne Prasad Alam", 22, PLUM, 700, fam=DISPLAY)
      + T(26, 74, "Founder &amp; Strategy Director", 13, INK2, 400, fam=SERIF, italic=True) + T(26, 176, "aijobmixer.com", 13, PLUM, 500) + mark3d(266, 22, 54, "Card mark"))
cards_art = affine((225, 420), (640, 195), (405, 635), 340, 200, c1, "Card back") + affine((620, 595), (1050, 350), (815, 825), 340, 200, c2, "Card front")
out.append(photo_tile("15 Card stack · photo", x, y, "cards.jpg", 150, 80, 960, cards_art, (CREAM, .5, PLUM, .03)))

H = ly + S
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<defs>{"".join(defs)}</defs>' + "".join(out) + "</svg>")
open("figma/aijm-logo-mockups.svg", "w").write(svg)
print(W, H, len(svg))
