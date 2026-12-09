# Out-of-home mockups (billboards / signage) for AI Job Mixer. Run from repo root.
import base64, re
ROOT = "figma/"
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
