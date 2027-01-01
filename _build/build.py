#!/usr/bin/env python3
"""Builds the Widdle Studio Apps site into OUT (a checkout of widdle-privacy).

Writes index.html, apps/<slug>/index.html, <slug>/support/index.html, 404.html
and assets/. Leaves every <slug>/index.html privacy policy alone.
Usage: python3 -I build.py OUT RAW_IMAGES_DIR
"""
import hashlib, html, json, math, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import data as D
import objects as O
from PIL import Image

OUT, RAW = sys.argv[1], sys.argv[2]
E = html.escape
SITE = "https://shuklamrajat.github.io/widdle-privacy/"
VER = hashlib.sha1(b"".join(open(os.path.join(HERE, "assets", f), "rb").read() for f in ("site.css", "site.js"))).hexdigest()[:8]
BY = {a["slug"]: a for a in D.APPS}

def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(text)

def slugify(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-").replace("--", "-")[:60]

def soft(hexc, amt=.62):
    h = hexc.lstrip("#"); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    mix = lambda c: round(c + (255 - c) * amt)
    return "#%02x%02x%02x" % (mix(r), mix(g), mix(b))

LOGO = '''<svg viewBox="0 0 48 48" aria-hidden="true"><path filter="url(#rough)" d="M7 22c3-11 14-16 24-14s13 12 10 21-13 13-22 11S4 33 7 22z" fill="#ffe45c"/>
<path filter="url(#rough)" d="M11 18l6 17 7-12 7 12 6-17" fill="none" stroke="#263530" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

def head(title, desc, depth, a=None, canon=""):
    r = "../" * depth
    style = f' style="--accent:{a["color"]};--accent-soft:{soft(a["color"])}"' if a else ""
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="#eef1ec"><link rel="canonical" href="{SITE}{canon}">
<link rel="preload" href="{r}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{r}assets/site.css?v={VER}">
</head><body{style}>{O.ROUGH}<a class="skip" href="#main">Skip to content</a>'''

def topbar(depth, current=None):
    r = "../" * depth
    links = "".join(f'<a href="{r}apps/{s}/"{" aria-current=page" if s == current else ""}>{E(BY[s]["name"])}</a>' for s in D.ORDER)
    return f'<header class="top"><div class="wrap"><a class="logo" href="{r or "./"}">{LOGO}<span>Widdle Studio Apps</span></a><nav class="nav" aria-label="Apps">{links}</nav></div></header>'

def footer(depth):
    r = "../" * depth
    apps = "".join(f'<li><a href="{r}apps/{s}/">{E(BY[s]["name"])}</a></li>' for s in D.ORDER)
    priv = "".join(f'<li><a href="{r}{s}/">{E(BY[s]["name"])} privacy</a></li>' for s in D.ORDER)
    return f'''<footer><div class="wrap cols">
<div><a class="logo" href="{r or "./"}">{LOGO}<span>Widdle Studio Apps</span></a><p style="margin-top:10px">Small, private apps for iPhone and iPad. No accounts, and what you type stays on your device.</p>
<p>Write to us at <a href="mailto:{D.EMAIL}">{D.EMAIL}</a>.</p></div>
<div><h4>Apps</h4><ul>{apps}<li><a href="{D.READER["site"]}">Widdle Reader</a></li></ul></div>
<div><h4>Privacy</h4><ul>{priv}</ul></div>
</div><div class="wrap" style="margin-top:22px">© 2027 Widdle Studios. Apple, iPhone and iPad are trademarks of Apple Inc.</div></footer>
<script src="{r}assets/site.js?v={VER}"></script></body></html>'''

def faq_block(items, fid, placeholder):
    qs = "".join(f'<details id="{fid}-{slugify(q)}"><summary>{E(q)}</summary><div class="ans">{E(a)}</div></details>' for q, a in items)
    return f'''<div class="faqtools"><label class="search"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
<input type="search" placeholder="{E(placeholder)}" aria-label="Search the questions" data-faq-search="{fid}"></label></div>
<div class="faq" id="{fid}">{qs}<p class="none">Nothing here matches that. Write to us at <a href="mailto:{D.EMAIL}">{D.EMAIL}</a> and we'll answer.</p></div>'''

def faq_jsonld(items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}).replace("</", "<\\/") + "</script>"

def letter(a=None):
    about = f"with {a['name']}" if a else ""
    subj = f"?subject={a['name']}%20help" if a else ""
    return f'''<div class="letter">{O.tape("#ffe45c", -4)}<h2>Stuck {E(about) or "on something"}? Write to us.</h2>
<p>A real person on our small team reads every email, usually within two working days. Tell us which iPhone or iPad you have and what you were trying to do. A screenshot helps a lot.</p>
<p class="sig">Devs at Widdle Studios</p><a class="btn solid" href="mailto:{D.EMAIL}{subj}">Email {D.EMAIL}</a></div>'''

# ---------- home ----------
SPOTS = {  # position of each paper scrap on the table: width, left, top, rotation
 "wagebird": ("36%", "2%", "4%", "-7deg"), "tipwell": ("30%", "38%", "0%", "5deg"),
 "glowshelf": ("33%", "67%", "6%", "9deg"), "wrenchnote": ("34%", "4%", "52%", "4deg"),
 "stashbird": ("26%", "40%", "44%", "-6deg"), "housetally": ("37%", "62%", "52%", "-4deg"),
}

def home():
    scraps = "".join(
        f'<a href="apps/{s}/" aria-label="{E(BY[s]["name"])}" style="--w:{SPOTS[s][0]};--x:{SPOTS[s][1]};--y:{SPOTS[s][2]};--rot:{SPOTS[s][3]};--d:{.1+i*.12:.2f}s">{O.OBJ[s](BY[s]["color"])}<span class="lbl">{E(BY[s]["name"])}</span></a>'
        for i, s in enumerate(["wagebird", "tipwell", "glowshelf", "wrenchnote", "stashbird", "housetally"]))

    def item(s):
        a, h = BY[s], D.HUMAN[s]
        return f'''<li style="--c:{a["color"] if not h["night"] else soft(a["color"], .35)}"><time>{h["time"]}</time><div>
<div class="who"><img src="assets/img/{s}-icon.png" alt="" width="46" height="46"><div><h3>{E(a["name"])}</h3><span>{E(a["subtitle"])}</span></div></div>
<p class="scene">{E(h["scene"])}</p>
<p class="was">{O.CROSS}<span>Instead of {E(h["before"][0][0].lower() + h["before"][0][1:])}.</span></p>
<a class="go" href="apps/{s}/">Meet {E(a["name"])}</a></div></li>'''

    day = "".join(item(s) for s in D.ORDER if not D.HUMAN[s]["night"])
    night = "".join(item(s) for s in D.ORDER if D.HUMAN[s]["night"])
    import random
    rnd = random.Random(4)
    stars = "".join(f'<circle cx="{rnd.uniform(2,98):.1f}%" cy="{rnd.uniform(14,96):.1f}%" r="{rnd.choice([1,1.2,1.6,2])}" style="animation-delay:-{rnd.uniform(0,4):.1f}s"/>' for _ in range(46))
    R = D.READER
    promises = [("No account, ever", "Open the app and start. There's nothing to sign up for and nothing to get locked out of."),
                ("Your data stays with you", "What you type lives on your iPhone or iPad. We never see it."),
                ("A backup every day", "Each app saves a copy on your device daily, and you can keep a backup file wherever you like."),
                ("Works with no signal", "At the pump, in the basement, on the night bus."),
                ("Free to start", f"Pro is {D.PRICE} after a 7-day free trial, and it removes the one small ad."),
                ("Made by a small team", "Write to us and a person who builds the apps writes back.")]
    prom = "".join(f'<li>{O.CHECK}<span><b>{E(t)}</b>{E(d)}</span></li>' for t, d in promises)
    return head("Widdle Studio Apps: small apps for the everyday chores", "Six small iPhone apps that take the napkin math and paper scraps out of your day: hours and pay, tips, your car, your home, your beauty shelf and your milk stash.", 0) + topbar(0) + f'''
<main id="main">
<section class="hero"><div class="wrap grid">
<div><h1>Less napkin math. More of your evening back.</h1>
<p class="lead">Timecards, tip receipts, the oil change sticker, a shoebox of warranties, the marker on the freezer bag. We make one small app for each of those little chores, so they stop living in your head.</p>
<div class="btns"><a class="btn solid" href="#day">See where they fit in your day</a><a class="btn line" href="#faq">Questions</a></div>
<p class="status"><i></i>All six are with Apple for review now, for iPhone and iPad.</p></div>
<div class="table">{scraps}<p class="note">each one is now an app {O.ARROW}</p></div>
</div></section>

<section id="day"><div class="wrap"><div class="intro"><h2>A day, a little lighter</h2>
<p class="lead">Nobody downloads an app for fun. You download it at the moment something gets annoying. Here's where ours show up.</p></div>
<ol class="day">{day}</ol></div></section>

<section class="nightfall"><svg class="sky" aria-hidden="true">{stars}</svg>
<svg class="moon" viewBox="0 0 80 80" aria-hidden="true"><path filter="url(#rough)" d="M52 8a32 32 0 1 0 20 46A26 26 0 0 1 52 8z" fill="#f3efd8"/></svg>
<div class="wrap"><div class="intro"><h2>And after everyone else is asleep</h2>
<p>Some of the hardest jobs happen late. These two are built for tired hands and dim screens.</p></div>
<ol class="day">{night}</ol></div></section>

<section><div class="wrap"><h2>Made the same way, every time</h2><ul class="promises">{prom}</ul>
<p style="margin-top:34px">Before these six, we made <a href="{R["site"]}">Widdle Reader</a>, a cozy audiobook player for the audiobooks you already own. It's on the App Store now.</p></div></section>

<section id="faq"><div class="wrap"><h2>Questions people ask us</h2>{faq_block(D.STUDIO_FAQ, "faq-studio", "Type a word, like Android or backup")}
<p style="margin-top:16px;color:var(--pencil)">Each app's page has its own questions too.</p></div></section>

<section><div class="wrap">{letter()}</div></section>
</main>{faq_jsonld(D.STUDIO_FAQ)}''' + footer(0)

# ---------- app page ----------
def app_page(a):
    s, h = a["slug"], D.HUMAN[a["slug"]]
    faq = a["extra_faq"] + D.common_faq(a)
    before = "".join(f"<li>{O.CROSS}<span>{E(x)}</span></li>" for x in h["before"])
    now = "".join(f"<li>{O.CHECK}<span>{E(x)}</span></li>" for x in h["now"])
    moments = "".join(f'<div><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in h["moments"])
    rots = ["-3deg", "1.5deg", "4deg"]
    shots = "".join(f'<figure class="shot" style="--r:{r}">{O.tape(["#ffe45c", soft(a["color"], .45), "#ffc9d6"][i], [-8, 5, -3][i])}<img src="../../assets/img/{s}-{n}.jpg" alt="{E(alt)}" width="420" height="912" loading="lazy"><figcaption>{E(alt.replace(a["name"] + " ", "", 1))}</figcaption></figure>'
                    for i, (n, alt, r) in enumerate(zip(a["shots"], a["shot_alt"], rots)))
    inside = "".join(f'<div><h3>{E(t)}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></div>' for _, t, items in a["features"])
    pro = "".join(f"<li>{O.CHECK}<span>{E(x)}</span></li>" for x in a["pro"])
    note = f'<p class="caveat">{E(a["note"])}</p>' if a["note"] else ""
    return head(f'{a["store_name"]} | Widdle Studio Apps', f'{a["store_name"]}. {h["headline"]} {a["subtitle"]}. Questions, backups, Pro and help.', 2, a, f"apps/{s}/") + topbar(2, s) + f'''
<main id="main">
<section class="apphero"><div class="wrap grid">
<div><div class="name"><img src="../../assets/img/{s}-icon.png" alt="" width="54" height="54">{E(a["store_name"])}</div>
<h1>{E(h["headline"])}</h1><p class="lead">{E(a["blurb"])}</p>
<div class="btns"><a class="btn solid" href="#better">What changes</a><a class="btn line" href="#faq">Questions</a></div>
<p class="status"><i></i>With Apple for review now. Coming soon for iPhone and iPad.</p></div>
<div class="stage"><p class="note">no more of this {O.ARROW}</p>{O.OBJ[s](a["color"])}</div>
</div></section>

<section id="better"><div class="wrap"><h2>What changes when you have it</h2>
<p class="lead">{E(h["scene"])}</p>
<div class="swap"><div class="col before"><h3>Without {E(a["name"])}</h3><ul>{before}</ul></div>
<div class="col now">{O.tape(soft(a["color"], .4), 3)}<h3>With {E(a["name"])}</h3><ul>{now}</ul></div></div></div></section>

<section style="padding-top:20px"><div class="wrap"><h2>The moments it's there for</h2><div class="moments">{moments}</div></div></section>

<section><div class="wrap"><h2>What it looks like</h2><div class="shots">{shots}</div></div></section>

<section><div class="wrap"><h2>Everything inside</h2><div class="inside">{inside}</div>{note}</div></section>

<section id="pro"><div class="wrap"><h2>Free to start</h2>
<div class="plans"><div class="plan free"><h3>Free</h3><div class="price">$0</div><p>{E(a["free"])}</p><p class="fine">One small banner ad pays for the free version.</p></div>
<div class="plan pro">{O.tape("#ffffff", -5)}<h3>{E(a["name"])} Pro</h3><div class="price">$9.99 <small>a year, after a 7-day free trial</small></div><ul>{pro}</ul>
<p class="fine">Bought through the App Store. It renews each year unless you cancel at least 24 hours before the period ends, in your Apple Account settings. <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms of Use</a>.</p></div></div></div></section>

<section id="faq"><div class="wrap"><h2>Questions about {E(a["name"])}</h2>{faq_block(faq, "faq-" + s, "Type a word, like backup or Pro")}</div></section>

<section id="support"><div class="wrap">{letter(a)}
<p style="text-align:center;margin:30px auto 0;color:var(--pencil)">Read the <a href="../../{s}/">{E(a["name"])} privacy policy</a>. In short, what you type stays on your device.</p></div></section>
</main>{faq_jsonld(faq)}''' + footer(2)

def support_page(a):
    s = a["slug"]; faq = a["extra_faq"] + D.common_faq(a)
    return head(f'{a["name"]} support | Widdle Studio Apps', f'Help and contact for {a["store_name"]}.', 2, a, f"{s}/support/") + topbar(2, s) + f'''
<main id="main"><section class="apphero" style="padding-bottom:0"><div class="wrap">
<div class="name"><img src="../../assets/img/{s}-icon.png" alt="" width="54" height="54">{E(a["store_name"])}</div>
<h1>Help with {E(a["name"])}</h1><p class="lead">Most answers are below. If yours isn't, write to us and a person on our team will reply.</p></div></section>
<section style="padding-top:24px"><div class="wrap">{letter(a)}</div></section>
<section style="padding-top:10px"><div class="wrap"><h2>Common questions</h2>{faq_block(faq, "faq-" + s, "Type a word, like backup or Pro")}
<div class="btns" style="margin-top:28px"><a class="btn line" href="../../apps/{s}/">All about {E(a["name"])}</a><a class="btn line" href="../">Privacy policy</a></div></div></section></main>''' + footer(2)

def notfound():
    return head("Page not found | Widdle Studio Apps", "This page isn't here.", 0).replace("<head>", '<head><base href="/widdle-privacy/">') + topbar(0) + f'''
<main id="main"><section class="hero"><div class="wrap" style="max-width:640px">
<div style="max-width:220px;rotate:-6deg;margin-bottom:20px">{O.OBJ["housetally"]("#b25847").replace("55&quot; TV","Lost page").replace('55" TV','Lost page')}</div>
<h1>This page got lost.</h1><p class="lead">The link may be old. Start from the home page, or write to {D.EMAIL}.</p>
<a class="btn solid" href="./">Go to the home page</a></div></section></main>''' + footer(0)

def assets():
    d = os.path.join(OUT, "assets"); os.makedirs(os.path.join(d, "img"), exist_ok=True)
    if os.path.isdir(os.path.join(d, "fonts")): shutil.rmtree(os.path.join(d, "fonts"))
    shutil.copytree(os.path.join(HERE, "assets", "fonts"), os.path.join(d, "fonts"))
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(HERE, "assets", f), os.path.join(d, f))
    open(os.path.join(d, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M7 22c3-11 14-16 24-14s13 12 10 21-13 13-22 11S4 33 7 22z" fill="#ffe45c"/><path d="M11 18l6 17 7-12 7 12 6-17" fill="none" stroke="#263530" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    for a in D.APPS:
        Image.open(os.path.join(RAW, f'{a["slug"]}-icon.png')).convert("RGB").resize((176, 176), Image.LANCZOS).save(os.path.join(d, "img", f'{a["slug"]}-icon.png'), optimize=True)
        for s in a["shots"]:
            Image.open(os.path.join(RAW, f'{a["slug"]}-{s}.png')).convert("RGB").resize((420, 912), Image.LANCZOS).save(os.path.join(d, "img", f'{a["slug"]}-{s}.jpg'), quality=84, optimize=True, progressive=True)

assets()
w("index.html", home())
w("404.html", notfound())
for a in D.APPS:
    w(f'apps/{a["slug"]}/index.html', app_page(a))
    w(f'{a["slug"]}/support/index.html', support_page(a))
print("built", OUT)
