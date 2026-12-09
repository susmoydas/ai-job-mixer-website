import sys
out=sys.argv[1]
DEFS='''<defs>
<radialGradient id="vin" cx="38%" cy="32%" r="75%"><stop offset="0" stop-color="#3a2540"/><stop offset=".55" stop-color="#1f1223"/><stop offset="1" stop-color="#120a14"/></radialGradient>
<linearGradient id="gloss" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".06"/></linearGradient>
<radialGradient id="lab" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#E4D3EA"/><stop offset="1" stop-color="#B89CC2"/></radialGradient>
<linearGradient id="arm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFAF0"/><stop offset="1" stop-color="#DCCFB8"/></linearGradient>
<radialGradient id="piv" cx="38%" cy="32%" r="70%"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E2D6C0"/></radialGradient>
<linearGradient id="head" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EEF1A6"/><stop offset="1" stop-color="#C9CD6A"/></linearGradient>
<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>'''
grooves=''.join(f'<circle cx="100" cy="120" r="{r}" fill="none" stroke="#CEB6D6" stroke-opacity="{.10 if i%2 else .16}" stroke-width=".9"/>' for i,r in enumerate(range(84,40,-6)))
MARK=f'''<g id="AI Job Mixer mark">
<ellipse cx="104" cy="214" rx="70" ry="5" fill="#120a14" fill-opacity=".18" filter="url(#soft)"/>
<circle cx="100" cy="120" r="92" fill="url(#vin)"/>
<circle cx="100" cy="120" r="91.5" fill="none" stroke="#CEB6D6" stroke-opacity=".22"/>
{grooves}
<circle cx="100" cy="120" r="92" fill="url(#gloss)"/>
<circle cx="100" cy="120" r="34" fill="url(#lab)"/>
<circle cx="100" cy="120" r="26" fill="none" stroke="#2D1A30" stroke-opacity=".12"/>
<circle cx="100" cy="120" r="4.5" fill="#120a14"/>
<path d="M200 34 L186 118 L150 150" fill="none" stroke="#120a14" stroke-opacity=".35" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" transform="translate(2 4)" filter="url(#soft)"/>
<path d="M200 34 L186 118 L150 150" fill="none" stroke="url(#arm)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(143 156) rotate(-41.6)"><rect x="-13" y="-8" width="26" height="16" rx="4" fill="url(#head)"/></g>
<circle cx="200" cy="34" r="17" fill="url(#piv)"/>
<circle cx="200" cy="34" r="17" fill="none" stroke="#2D1A30" stroke-opacity=".10"/>
<circle cx="200" cy="34" r="6" fill="#2D1A30"/>
</g>'''
def svg(w,h,vb,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{DEFS}{body}</svg>'
def word(x,y,s,c1,c2): return f'<text x="{x}" y="{y}" font-family="Inter Tight, Inter, sans-serif" font-weight="700" font-size="{s}" letter-spacing="-1.5" fill="{c1}">AI Job <tspan font-family="Newsreader, Georgia, serif" font-style="italic" font-weight="400" letter-spacing="0" fill="{c2}">Mixer</tspan></text>'
open(out+'/aijm-logo-3d-mark.svg','w').write(svg(880,880,"0 10 228 218",MARK))
open(out+'/aijm-logo-3d-light.svg','w').write(svg(1720,440,"0 10 660 218",MARK+word(250,148,66,"#2D1A30","#8D7291")))
open(out+'/aijm-logo-3d-dark.svg','w').write(svg(1720,440,"0 10 660 218",MARK+word(250,148,66,"#F7EEDC","#CEB6D6")))
