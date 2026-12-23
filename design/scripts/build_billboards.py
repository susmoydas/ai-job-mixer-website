# Out-of-home mockups (billboards / signage) for AI Job Mixer. Run from the design/ folder: python3 scripts/build_billboards.py
import base64, re
ROOT = ""
logo = open(ROOT + "logo/aijm-logo-3d-mark.svg").read()
LDEFS = re.search(r"<defs>(.*?)</defs>", logo, re.S).group(1)
LMARK = re.search(r'(<g id="AI Job Mixer mark">.*</g>)', logo, re.S).group(1)
# drop the floor shadow for use on posters
LMARK = re.sub(r'<ellipse cx="104" cy="214"[^>]*/>', "", LMARK)
NIGHT, PLUM, MAUVE, LAV, CREAM, YEL = "#120a14", "#2D1A30", "#8D7291", "#CEB6D6", "#F7EEDC", "#E1E58A"
DISPLAY = "Inter Tight, Inter, sans-serif"; SERIF = "Newsreader, Georgia, serif"

def img(f):
    return "data:image/jpeg;base64," + base64.b64encode(open(ROOT + "photos/" + f, "rb").read()).decode()

def mark(x, y, s):  # mark drawn in a 228-wide box
    k = s / 228
    return f'<g transform="translate({x} {y}) scale({k:.4f}) translate(0 -10)">{LMARK}</g>'

def word(x, y, s, c1=CREAM, c2=LAV, anchor="middle"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{DISPLAY}" font-weight="700" font-size="{s}" letter-spacing="{-s*.02:.1f}" fill="{c1}">AI Job '
            f'<tspan font-family="{SERIF}" font-style="italic" font-weight="400" letter-spacing="0" fill="{c2}">Mixer</tspan></text>')

def poster(pid, w, h, line1, line2, sub, layout="center"):
    """Poster artwork in its own w×h space: plum field, soft light band, logo, headline."""
    g = (f'<linearGradient id="{pid}bg" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#3a2340"/><stop offset=".55" stop-color="{PLUM}"/><stop offset="1" stop-color="#1c1020"/></linearGradient>'
         f'<radialGradient id="{pid}glow" cx=".5" cy=".3" r=".6"><stop offset="0" stop-color="{MAUVE}" stop-opacity=".55"/><stop offset="1" stop-color="{MAUVE}" stop-opacity="0"/></radialGradient>'
         f'<linearGradient id="{pid}band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LAV}" stop-opacity=".22"/><stop offset="1" stop-color="{LAV}" stop-opacity=".04"/></linearGradient>'
         f'<clipPath id="{pid}c"><rect width="{w}" height="{h}"/></clipPath>')
    b = [f'<rect width="{w}" height="{h}" fill="url(#{pid}bg)"/>',
         f'<rect width="{w}" height="{h}" fill="url(#{pid}glow)"/>',
         # two soft diagonal bands, like the references
         f'<path d="M0 {h*.2} L{w} {h*.04} L{w} {h*.1} Q{w*.96} {h*.13} {w*.9} {h*.14} L0 {h*.3}Z" fill="url(#{pid}band)"/>',
         f'<path d="M0 {h*.9} L{w} {h*.74} L{w} {h} L0 {h}Z" fill="url(#{pid}band)"/>']
    if layout == "center":
        s = w * .42
        b.append(mark(w/2 - s*.47, h*.17, s))
        fs = w * .085
        b.append(f'<text x="{w/2}" y="{h*.6}" text-anchor="middle" font-family="{DISPLAY}" font-weight="700" font-size="{fs:.0f}" letter-spacing="{-fs*.03:.1f}" fill="{CREAM}">{line1}</text>')
        b.append(f'<text x="{w/2}" y="{h*.6+fs*1.1:.0f}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="{fs*1.05:.0f}" fill="{LAV}">{line2}</text>')
        b.append(f'<text x="{w/2}" y="{h*.6+fs*2.05:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="{w*.03:.0f}" fill="{CREAM}" fill-opacity=".75">{sub}</text>')
        b.append(word(w/2, h*.94, w*.055))
    else:  # left-aligned, big type, mark as a large watermark
        b.append(f'<g opacity=".12">{mark(w*.45, h*.42, w*.8)}</g>')
        b.append(mark(w*.08, h*.07, w*.12))
        b.append(word(w*.22, h*.07 + w*.085, w*.045, anchor="start"))
        fs = w * .11
        b.append(f'<text x="{w*.08}" y="{h*.5}" font-family="{DISPLAY}" font-weight="500" font-size="{fs:.0f}" letter-spacing="{-fs*.04:.1f}" fill="{LAV}">{line1}</text>')
        b.append(f'<text x="{w*.08}" y="{h*.5+fs*1.05:.0f}" font-family="{DISPLAY}" font-weight="500" font-size="{fs:.0f}" letter-spacing="{-fs*.04:.1f}" fill="{LAV}">{line2}</text>')
        b.append(f'<text x="{w*.08}" y="{h*.5+fs*2.2:.0f}" font-family="{DISPLAY}" font-weight="700" font-size="{fs*.5:.0f}" letter-spacing="{-fs*.015:.1f}" fill="{CREAM}">{sub}</text>')
    return g, f'<g clip-path="url(#{pid}c)">' + "".join(b) + "</g>"

def save(name, w, h, defs, body):
    open(ROOT + "billboards/" + name, "w").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{LDEFS}{defs}'
        f'<filter id="bl20"><feGaussianBlur stdDeviation="20"/></filter><filter id="bl6"><feGaussianBlur stdDeviation="6"/></filter></defs>{body}</svg>')

W, H = 1080, 1350

# 1 — lobby digital screen (portrait), like the omnis reference
pd, pa = poster("p1", 600, 1000, "All your tracks.", "One record.", "Your work, your story, one place.")
k = W / 900 * 1.0  # show a 900-wide slice of the lobby, scaled up
body = (f'<image id="Lobby photo" href="{img("lobby.jpg")}" x="-660" y="0" width="2400" height="1350" preserveAspectRatio="none"/>'
        f'<rect width="{W}" height="{H}" fill="{NIGHT}" fill-opacity=".35"/>'
        f'<rect y="{H*.7}" width="{W}" height="{H*.3}" fill="{NIGHT}" fill-opacity=".35"/>'
        # light spill from the screen on the floor
        f'<ellipse cx="540" cy="1250" rx="360" ry="40" fill="{MAUVE}" fill-opacity=".35" filter="url(#bl20)"/>'
        # stand
        f'<rect x="420" y="1150" width="10" height="160" fill="#0c0c0c"/><rect x="650" y="1150" width="10" height="160" fill="#0c0c0c"/>'
        f'<g id="Screen"><rect x="226" y="136" width="628" height="1028" rx="10" fill="#0b0b0c"/>'
        f'<g transform="translate(240 150)">{pa}</g>'
        f'<rect x="240" y="150" width="600" height="1000" fill="url(#scrGloss)"/></g>')
pd += (f'<linearGradient id="scrGloss" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient>')
save("01-lobby-screen.svg", W, H, pd, body)

# 2 — building billboard at dusk, like the porvenir reference
pd, pa = poster("p2", 700, 900, "Stop applying.", "Start playing.", "Build your record", layout="left")
win = "".join(f'<rect x="{x}" y="{y}" width="34" height="46" fill="#2a2430" opacity="{.55 if (x+y)%3 else .9}"/>' for x in range(840, 1060, 52) for y in range(300, 1350, 70))
win2 = "".join(f'<rect x="{x}" y="{y}" width="22" height="30" fill="#c9bfd0" opacity=".35"/>' for x in range(20, 150, 36) for y in range(520, 1350, 44))
lights = "".join(f'<g><path d="M{x} 210 L{x-30} 150" stroke="#1a1a1a" stroke-width="4"/><rect x="{x-44}" y="140" width="28" height="12" rx="3" fill="#222"/>'
                 f'<path d="M{x-30} 152 L{x-150} 520 L{x+90} 520Z" fill="#fff" fill-opacity=".025"/></g>' for x in (330, 500, 670, 840))
body = (f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
        f'<ellipse cx="200" cy="200" rx="260" ry="60" fill="#fff" fill-opacity=".25" filter="url(#bl20)"/>'
        f'<rect x="0" y="480" width="170" height="870" fill="#4d4655"/>{win2}'
        f'<path d="M820 230 L1080 270 L1080 1350 L820 1350Z" fill="#3a3340"/>{win}'
        f'<rect x="190" y="1180" width="640" height="170" fill="#5c5560"/>'
        + "".join(f'<rect x="{x}" y="1200" width="60" height="150" fill="#2b3a40" opacity=".8"/>' for x in range(205, 820, 76)) +
        f'<g id="Billboard" transform="matrix(.9 -.03 0 1 190 230)"><rect x="-6" y="-6" width="712" height="912" fill="#151018"/>{pa}</g>'
        + lights)
pd += f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f86a8"/><stop offset=".6" stop-color="#cbbfd2"/><stop offset="1" stop-color="#efe3d8"/></linearGradient>'
save("02-building-billboard.svg", W, H, pd, body)

# 3 — night street lightbox with passers-by, like the kaevo reference
pd, pa = poster("p3", 400, 565, "Your career,", "on one record.", "aijobmixer.com")
k = .9; cx, cy = 200, 500
art = (f'<g transform="translate({-cx*k} {-cy*k}) scale({k})">'
       f'<image href="{img("lightbox.jpg")}" width="1600" height="2133" preserveAspectRatio="none"/>'
       f'<g transform="translate(600 790)">{pa}</g>'
       f'<rect x="600" y="790" width="400" height="565" fill="url(#scrGloss)"/></g>')
pd += f'<linearGradient id="scrGloss" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".08"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient>'
walker = ('<g fill="#07060a" opacity=".92"><ellipse cx="0" cy="-330" rx="34" ry="40"/><path d="M-50 -280 Q0 -300 50 -280 L64 -60 L30 -60 L40 160 L10 160 L0 -20 L-12 160 L-42 160 L-30 -60 L-64 -60Z"/></g>')
body = (art + f'<rect width="{W}" height="{H}" fill="{PLUM}" fill-opacity=".25" style="mix-blend-mode:color"/>'
        f'<ellipse cx="{(800-cx)*k}" cy="{(1080-cy)*k}" rx="260" ry="320" fill="{MAUVE}" fill-opacity=".18" filter="url(#bl20)"/>'
        f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
pd += f'<radialGradient id="vig" cx=".5" cy=".45" r=".75"><stop offset=".55" stop-color="{NIGHT}" stop-opacity="0"/><stop offset="1" stop-color="{NIGHT}" stop-opacity=".7"/></radialGradient>'
save("03-night-lightbox.svg", W, H, pd, body)
print("ok")

# ---------- round 2: banner trio, wall poster trio, landscape night screen ----------
def T(x, y, txt, s, col, wt=700, anchor="start", fam=DISPLAY, it=False, ls=None):
    ls = -s * .03 if ls is None else ls
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}" font-weight="{wt}" font-size="{s:.0f}" letter-spacing="{ls:.1f}"{" font-style=\"italic\"" if it else ""} fill="{col}">{txt}</text>'

def flatmark(x, y, s, disc=PLUM, lab=LAV, arm=CREAM):  # flat brand mark for print
    k = s / 228
    return (f'<g transform="translate({x} {y}) scale({k:.4f}) translate(0 -10)"><circle cx="100" cy="120" r="92" fill="{disc}"/>'
            + "".join(f'<circle cx="100" cy="120" r="{r}" fill="none" stroke="{lab}" stroke-opacity=".25" stroke-width="1.4"/>' for r in (80, 68, 56, 44)) +
            f'<circle cx="100" cy="120" r="34" fill="{lab}"/><circle cx="100" cy="120" r="5" fill="{disc}"/>'
            f'<path d="M200 34 L186 118 L150 150" fill="none" stroke="{arm}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g transform="translate(143 156) rotate(-41.6)"><rect x="-13" y="-8" width="26" height="16" rx="4" fill="{YEL}"/></g>'
            f'<circle cx="200" cy="34" r="17" fill="{arm}"/><circle cx="200" cy="34" r="6" fill="{disc}"/></g>')

def lockup(x, y, s, c1, c2, disc=PLUM, lab=LAV, arm=CREAM):
    return flatmark(x, y - s * .8, s, disc, lab, arm) + T(x + s * 1.12, y, "AI Job ", s * .62, c1) + \
        f'<text x="{x + s*1.12 + s*2.05:.0f}" y="{y}" font-family="{SERIF}" font-style="italic" font-size="{s*.66:.0f}" fill="{c2}">Mixer</text>'

def banner(i, w=300, h=620):
    pid = f"bn{i}"
    if i == 0:
        b = (f'<rect width="{w}" height="{h}" fill="{CREAM}"/><rect y="{h*.62}" width="{w}" height="{h*.38}" fill="url(#{pid}g)"/>'
             + lockup(24, 52, 30, PLUM, MAUVE) +
             f'<rect x="24" y="96" width="{w-48}" height="200" rx="22" fill="{PLUM}"/>'
             + T(44, 150, "Your work.", 34, CREAM) + T(44, 190, "Your record.", 34, CREAM) + T(44, 236, "Your next role.", 34, LAV, 400, fam=SERIF, it=True, ls=0) +
             T(24, 338, "One record that grows with you —", 14, "#6F6772", 400, fam="Inter, sans-serif", ls=0) +
             T(24, 358, "from first CV to final offer.", 14, "#6F6772", 400, fam="Inter, sans-serif", ls=0) +
             f'<rect x="24" y="{h-150}" width="104" height="104" rx="10" fill="#fff"/>'
             + "".join(f'<rect x="{34+ (j%7)*12}" y="{h-140+(j//7)*12}" width="10" height="10" fill="{PLUM}"/>' for j in range(49) if (j*7+3) % 5 < 3)
             + T(140, h - 60, "aijobmixer.com", 14, CREAM, 500, fam="Inter, sans-serif", ls=0))
        g = f'<linearGradient id="{pid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LAV}" stop-opacity="0"/><stop offset="1" stop-color="{MAUVE}"/></linearGradient>'
    elif i == 1:
        b = (f'<rect width="{w}" height="{h}" fill="url(#{pid}g)"/>' + flatmark(w/2 - 100, 70, 210, CREAM, PLUM, LAV) +
             T(28, 400, "Find.", 34, CREAM) + T(28, 440, "Apply.", 34, CREAM) + T(28, 480, "Get hired.", 34, YEL) +
             T(28, 522, "Jobs, CV, interviews and offers —", 14, CREAM, 400, fam="Inter, sans-serif", ls=0) +
             T(28, 542, "all on one record.", 14, CREAM, 400, fam="Inter, sans-serif", ls=0))
        g = f'<linearGradient id="{pid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2340"/><stop offset="1" stop-color="{MAUVE}"/></linearGradient>'
    else:
        b = (f'<rect width="{w}" height="{h}" fill="{CREAM}"/><rect y="{h*.5}" width="{w}" height="{h*.5}" fill="url(#{pid}g)"/>'
             + lockup(24, 52, 30, PLUM, MAUVE) +
             T(24, 130, "Your story.", 32, PLUM) + T(24, 168, "Your tracks.", 32, MAUVE) + T(24, 206, "One record.", 32, PLUM) +
             f'<g opacity=".95">{flatmark(40, 300, 260, PLUM, LAV, CREAM)}</g>')
        g = f'<linearGradient id="{pid}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{LAV}" stop-opacity="0"/><stop offset="1" stop-color="{LAV}"/></linearGradient>'
    return g, f'<clipPath id="{pid}c"><rect width="{w}" height="{h}"/></clipPath>', f'<g clip-path="url(#{pid}c)">{b}</g>'

# 4 — hanging banner trio in a dark hall
defs, body = "", [f'<rect width="{W}" height="{H}" fill="#0b090c"/>']
for yy in (90, 170, 250):
    body.append(f'<rect x="0" y="{yy}" width="{W}" height="14" fill="#1a171c"/>')
body += [f'<circle cx="{x}" cy="{y}" r="5" fill="#fff" fill-opacity=".8"/><circle cx="{x}" cy="{y}" r="18" fill="#fff" fill-opacity=".08"/>' for x in range(60, 1080, 140) for y in (1180, 1260)]
for i, (x, y, rot) in enumerate([(60, 330, -1.5), (390, 300, 0), (720, 330, 1.5)]):
    g, c, art = banner(i); defs += g + c
    body.append(f'<path d="M{x+20} 0 L{x+20} {y}" stroke="#6b6670" stroke-width="1.5"/><path d="M{x+280} 0 L{x+280} {y}" stroke="#6b6670" stroke-width="1.5"/>')
    body.append(f'<g id="Banner {i+1}" transform="translate({x} {y}) rotate({rot} 150 0)"><rect x="-2" y="-6" width="304" height="10" rx="3" fill="#2a2a2a"/>{art}'
                f'<rect width="300" height="620" fill="url(#cloth)"/><rect x="-2" y="614" width="304" height="10" rx="3" fill="#2a2a2a"/></g>')
defs += '<linearGradient id="cloth" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity=".18"/><stop offset=".2" stop-color="#fff" stop-opacity=".06"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>'
save("04-hanging-banners.svg", W, H, defs, "".join(body))

# 5 — wall poster trio with raking light
def wposter(i, w=300, h=470):
    if i == 0:
        b = (f'<rect width="{w}" height="{h}" fill="{PAPER if False else "#F6F2EA"}"/>' + T(22, 46, "AI Job", 24, PLUM) +
             f'<text x="104" y="46" font-family="{SERIF}" font-style="italic" font-size="25" fill="{MAUVE}">Mixer</text>' +
             T(w-22, 40, "Your career.", 12, "#6F6772", 400, "end", "Inter, sans-serif", ls=0) + T(w-22, 56, "On one record.", 12, "#6F6772", 400, "end", "Inter, sans-serif", ls=0) +
             f'<rect x="22" y="100" width="{w-44}" height="{w-44}" fill="{PLUM}"/>' + flatmark(48, 126, 200, CREAM, PLUM, LAV) +
             T(22, h-22, "aijobmixer.com", 11, "#6F6772", 500, fam="Inter, sans-serif", ls=0))
    elif i == 1:
        b = (f'<rect width="{w}" height="{h}" fill="{NIGHT}"/>' + flatmark(22, 22, 30, PLUM, LAV, CREAM) + T(w-22, 44, "AI Job Mixer", 18, CREAM, 600, "end") +
             T(22, 120, "Built for", 30, CREAM) + T(22, 156, "people.", 30, LAV) + T(22, 192, "Designed", 30, CREAM) + T(22, 228, "for careers.", 30, LAV) +
             f'<path d="M150 260 Q{w} 230 {w} 300 L{w} {h} L0 {h} L0 380 Q90 300 150 260Z" fill="{MAUVE}"/>'
             f'<path d="M0 {h} L0 400 Q120 330 {w} 360 L{w} {h}Z" fill="{PLUM}"/>'
             + flatmark(w*.38, h*.66, 110, NIGHT, LAV, CREAM) + T(22, h-20, "aijobmixer.com", 11, CREAM, 500, fam="Inter, sans-serif", ls=0))
    else:
        b = (f'<rect width="{w}" height="{h}" fill="url(#wp2)"/>' + T(22, 64, "AI Job", 44, CREAM) +
             f'<text x="22" y="110" font-family="{SERIF}" font-style="italic" font-size="46" fill="{LAV}">Mixer</text>'
             + flatmark(60, 150, 190, CREAM, PLUM, LAV) +
             T(22, h-80, "Your work.", 17, CREAM, 500) + T(22, h-58, "Your record.", 17, CREAM, 500) + T(22, h-36, "Your next step.", 17, YEL, 500) +
             T(w-22, h-36, "aijobmixer.com", 10, CREAM, 500, "end", "Inter, sans-serif", ls=0))
    return f'<g clip-path="url(#wpc)">{b}</g>'
defs = (f'<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4648"/><stop offset="1" stop-color="#2c2a2b"/></linearGradient>'
        f'<linearGradient id="wp2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2f52"/><stop offset="1" stop-color="{PLUM}"/></linearGradient>'
        '<clipPath id="wpc"><rect width="300" height="470"/></clipPath>')
body = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>', f'<rect y="1080" width="{W}" height="270" fill="#1d1b1c"/>',
        f'<path d="M0 0 L520 0 L1080 520 L1080 780 Z" fill="#fff" fill-opacity=".07"/>']
for i, x in enumerate((60, 390, 720)):
    body.append(f'<g id="Poster {i+1}" transform="translate({x} 360)"><rect x="-10" y="-10" width="320" height="490" fill="#111"/>{wposter(i)}</g>')
body.append(f'<path d="M0 360 L240 360 L700 1100 L0 1100 Z" fill="#000" fill-opacity=".28"/>')  # raking shadow across posters
body.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
defs += f'<radialGradient id="vig" cx=".5" cy=".45" r=".8"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>'
save("05-wall-posters.svg", W, H, defs, "".join(body))

# 6 — landscape night screen with passers-by blur, like the kaevo reference
defs = (f'<radialGradient id="scr" cx=".5" cy=".9" r=".9"><stop offset="0" stop-color="{LAV}"/><stop offset=".45" stop-color="{MAUVE}"/><stop offset="1" stop-color="{PLUM}"/></radialGradient>'
        f'<linearGradient id="street" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1820"/><stop offset="1" stop-color="#0d0b0f"/></linearGradient>'
        '<filter id="mb"><feGaussianBlur stdDeviation="14 4"/></filter>')
body = [f'<rect width="{W}" height="{H}" fill="#0a080c"/>', f'<rect y="900" width="{W}" height="450" fill="url(#street)"/>',
        f'<rect x="0" y="40" width="{W}" height="14" fill="#cfc6d8" fill-opacity=".7"/>',
        f'<rect x="130" y="330" width="820" height="560" fill="#16131a"/>',
        f'<g id="Screen"><rect x="150" y="350" width="780" height="440" fill="url(#scr)"/>'
        + T(540, 520, "Your CV is costing", 44, CREAM, 500, "middle") + T(540, 572, "you interviews.", 44, CREAM, 500, "middle") +
        T(540, 618, "We fix that.", 20, CREAM, 400, "middle", "Inter, sans-serif", ls=0) + lockup(430, 712, 34, CREAM, LAV, CREAM, PLUM, LAV) + '</g>',
        f'<rect x="150" y="790" width="780" height="40" fill="#0e0c10"/>',
        f'<ellipse cx="540" cy="930" rx="420" ry="40" fill="{MAUVE}" fill-opacity=".25" filter="url(#bl20)"/>',
        f'<rect y="1050" width="{W}" height="6" fill="#bdb6c4" fill-opacity=".3"/>',
        # blurred passers-by, simple and soft so they read as motion, not cut-outs
        f'<g filter="url(#mb)" fill="#050406"><ellipse cx="190" cy="760" rx="70" ry="80"/><rect x="100" y="820" width="190" height="530" rx="80"/></g>',
        f'<g filter="url(#bl6)" fill="#060508"><ellipse cx="800" cy="700" rx="30" ry="36"/><path d="M760 740 Q800 725 840 740 L855 940 L830 940 L860 1160 L835 1165 L800 980 L770 1165 L745 1160 L770 940 L748 940Z"/></g>',
        f'<rect width="{W}" height="{H}" fill="url(#vig)"/>']
defs += f'<radialGradient id="vig" cx=".5" cy=".45" r=".8"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'
save("06-night-screen.svg", W, H, defs, "".join(body))
print("round 2 ok")
