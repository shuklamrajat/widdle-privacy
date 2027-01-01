# The real paper thing each app replaces, drawn by hand in SVG.
# Every drawing uses the page's shared filter #rough for a pencil wobble,
# and Caveat (class "h") for handwriting.

ROUGH = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
<filter id="paper" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#2a3a33" flood-opacity=".18"/></filter>
</defs></svg>'''

INK = "#263530"

def timecard(c):
    rows = [("Mon", "8:58", "5:04"), ("Tue", "9:02", "5:31"), ("Wed", "1:57", "11:12"), ("Thu", "2:00", "10:46"), ("Fri", "8:55", "7:20")]
    r = "".join(
        f'<line x1="22" y1="{92+i*26}" x2="238" y2="{92+i*26}" stroke="#c9d3cd" stroke-width="1.4"/>'
        f'<text x="30" y="{86+i*26}" class="h" font-size="20" fill="{INK}">{d}</text>'
        f'<text x="100" y="{86+i*26}" font-size="15" font-family="Courier New,monospace" font-weight="700" fill="#c0392b" class="stamp" style="animation-delay:{.4+i*.18:.2f}s">{a}</text>'
        f'<text x="170" y="{86+i*26}" font-size="15" font-family="Courier New,monospace" font-weight="700" fill="#2b59c3" class="stamp" style="animation-delay:{.5+i*.18:.2f}s">{b}</text>'
        for i, (d, a, b) in enumerate(rows))
    return f'''<svg viewBox="0 0 260 260" class="obj" role="img" aria-label="A paper time card with punched shift times">
<g filter="url(#paper)"><rect x="10" y="10" width="240" height="240" rx="6" fill="#fffef9"/></g>
<g filter="url(#rough)"><rect x="10" y="10" width="240" height="240" rx="6" fill="none" stroke="{INK}" stroke-width="2"/>
<circle cx="130" cy="26" r="6" fill="none" stroke="{INK}" stroke-width="2"/>
<text x="22" y="52" font-size="22" font-weight="800" fill="{c}">Time card</text>{r}
<path d="M150 232c10-14 60-14 86 0" fill="none" stroke="#ffe45c" stroke-width="16" stroke-linecap="round" opacity=".85"/>
<text x="152" y="238" class="h" font-size="24" fill="{INK}">$1,235?</text></g></svg>'''

def receipt(c):
    zig = "".join(f"L{20+i*12} {248 if i%2==0 else 256}" for i in range(19))
    return f'''<svg viewBox="0 0 260 280" class="obj" role="img" aria-label="A restaurant receipt with a tip written in">
<g filter="url(#paper)"><path d="M20 12h220v236{zig[1:]}L20 248z" fill="#fffef9"/></g>
<g filter="url(#rough)" fill="{INK}"><path d="M20 12h220v236{zig[1:]}L20 248z" fill="none" stroke="{INK}" stroke-width="1.8"/>
<text x="130" y="44" text-anchor="middle" font-size="17" font-weight="800" fill="{c}">Table 12</text>
<g font-family="Courier New,monospace" font-size="13"><text x="36" y="78">2 pasta</text><text x="224" y="78" text-anchor="end">38.00</text>
<text x="36" y="98">wine</text><text x="224" y="98" text-anchor="end">24.00</text><text x="36" y="118">dessert</text><text x="224" y="118" text-anchor="end">11.50</text>
<text x="36" y="146">Subtotal</text><text x="224" y="146" text-anchor="end">73.50</text><text x="36" y="176">Tip</text></g>
<line x1="90" y1="180" x2="224" y2="180" stroke="{INK}" stroke-width="1.2"/>
<text x="150" y="176" class="h draw-in" font-size="28" fill="#2b59c3">15.00</text>
<text x="36" y="214" font-family="Courier New,monospace" font-size="13">Total</text>
<text x="150" y="214" class="h" font-size="28" fill="#2b59c3">88.50</text>
<text x="70" y="240" class="h" font-size="20" fill="#8a948f">thank you!!</text></g></svg>'''

def oil_sticker(c):
    return f'''<svg viewBox="0 0 260 230" class="obj" role="img" aria-label="An oil change reminder sticker">
<g filter="url(#paper)"><rect x="14" y="14" width="232" height="200" rx="26" fill="#fffef9"/></g>
<g filter="url(#rough)"><rect x="14" y="14" width="232" height="200" rx="26" fill="none" stroke="{INK}" stroke-width="2"/>
<rect x="14" y="14" width="232" height="50" rx="26" fill="{c}"/><rect x="14" y="40" width="232" height="24" fill="{c}"/>
<text x="130" y="48" text-anchor="middle" font-size="20" font-weight="800" fill="#fff">Next service</text>
<text x="34" y="102" font-size="14" fill="#5d6b64">at</text><text x="62" y="104" class="h" font-size="30" fill="{INK}">48,200 km</text>
<text x="34" y="146" font-size="14" fill="#5d6b64">or</text><text x="62" y="148" class="h" font-size="30" fill="{INK}">June 14</text>
<text x="34" y="192" class="h" font-size="20" fill="#8a948f">whichever comes first</text></g></svg>'''

def tag(c):
    return f'''<svg viewBox="0 0 280 220" class="obj" role="img" aria-label="A luggage tag label for a TV">
<g filter="url(#rough)"><path class="swing-string" d="M40 100c-24-30-10-70 10-84" fill="none" stroke="#b08a5a" stroke-width="3"/></g>
<g class="swing"><g filter="url(#paper)"><path d="M60 50h190a14 14 0 0 1 14 14v110a14 14 0 0 1-14 14H60l-34-44v-50z" fill="#fffef9"/></g>
<g filter="url(#rough)"><path d="M60 50h190a14 14 0 0 1 14 14v110a14 14 0 0 1-14 14H60l-34-44v-50z" fill="none" stroke="{INK}" stroke-width="2"/>
<circle cx="50" cy="119" r="8" fill="none" stroke="{INK}" stroke-width="2"/>
<text x="80" y="88" font-size="19" font-weight="800" fill="{c}">55" TV</text>
<text x="80" y="118" class="h" font-size="22" fill="{INK}">Living room · $649</text>
<text x="80" y="146" class="h" font-size="22" fill="{INK}">serial LG55-0931</text>
<text x="80" y="174" class="h" font-size="22" fill="#c0392b">warranty till Mar '28</text></g></g></svg>'''

def jar_label(c):
    return f'''<svg viewBox="0 0 260 250" class="obj" role="img" aria-label="A cosmetic jar label with an open-jar 12 month symbol">
<g filter="url(#paper)"><ellipse cx="130" cy="125" rx="112" ry="106" fill="#fffef9"/></g>
<g filter="url(#rough)"><ellipse cx="130" cy="125" rx="112" ry="106" fill="none" stroke="{INK}" stroke-width="2"/>
<ellipse cx="130" cy="125" rx="98" ry="92" fill="none" stroke="{c}" stroke-width="1.6" stroke-dasharray="4 6"/>
<text x="130" y="82" text-anchor="middle" font-size="20" font-weight="800" fill="{c}">Vitamin C serum</text>
<g transform="translate(96 96)"><path d="M6 16h56l-5 36H11z" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/><path d="M4 16l6-14 48 4" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
<text x="34" y="44" text-anchor="middle" font-size="16" font-weight="800" fill="{INK}">12M</text></g>
<text x="130" y="184" text-anchor="middle" class="h" font-size="24" fill="{INK}">opened Oct 3</text>
<text x="130" y="210" text-anchor="middle" class="h" font-size="20" fill="#c0392b">use by next week!</text></g></svg>'''

def freezer_bag(c):
    return f'''<svg viewBox="0 0 240 280" class="obj" role="img" aria-label="A breast milk freezer bag with a handwritten label">
<g filter="url(#paper)"><path d="M30 30h180v200c0 18-14 34-34 34H64c-20 0-34-16-34-34z" fill="#f4f9ff"/></g>
<g filter="url(#rough)"><path d="M30 30h180v200c0 18-14 34-34 34H64c-20 0-34-16-34-34z" fill="none" stroke="#7b98b8" stroke-width="2"/>
<rect x="30" y="30" width="180" height="16" fill="#cfe0f2" stroke="#7b98b8" stroke-width="1.6"/>
<path d="M44 180c40-10 112-10 152 0v40c0 14-10 30-30 30H74c-20 0-30-16-30-30z" fill="#fff6e8"/>
<g transform="rotate(-4 120 110)"><rect x="52" y="70" width="136" height="80" fill="#f2e2b8" opacity=".95"/>
<text x="120" y="102" text-anchor="middle" class="h" font-size="26" fill="{INK}">4 oz · Dec 30</text>
<text x="120" y="132" text-anchor="middle" class="h" font-size="24" fill="{c}">3:10 am</text></g></g></svg>'''

OBJ = {"wagebird": timecard, "tipwell": receipt, "wrenchnote": oil_sticker,
       "housetally": tag, "glowshelf": jar_label, "stashbird": freezer_bag}

def tape(color="#ffe45c", rot=-6):
    return f'<span class="tape" style="--r:{rot}deg;background:{color}" aria-hidden="true"></span>'

CHECK = '<svg class="tick" viewBox="0 0 28 28" aria-hidden="true"><path filter="url(#rough)" d="M4 15l7 7L24 5" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg class="tick" viewBox="0 0 28 28" aria-hidden="true"><path filter="url(#rough)" d="M6 6l16 16M22 6L6 22" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>'
ARROW = '<svg class="scribble-arrow" viewBox="0 0 120 70" aria-hidden="true"><path filter="url(#rough)" d="M6 10c30 2 70 10 96 44m0 0l-3-20m3 20l-19-6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
