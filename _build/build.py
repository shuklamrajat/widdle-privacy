#!/usr/bin/env python3
"""Builds the Widdle Studio Apps site into OUT (a checkout of widdle-privacy).

Writes: index.html, apps/<slug>/index.html, <slug>/support/index.html,
404.html, assets/. Leaves every <slug>/index.html privacy policy alone.
Usage: python3 -I build.py OUT RAW_IMAGES_DIR
"""
import hashlib, html, json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D
from PIL import Image

OUT, RAW = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape
SITE = "https://shuklamrajat.github.io/widdle-privacy/"
VER = hashlib.sha1(b"".join(open(os.path.join(HERE, "assets", f), "rb").read() for f in ("site.css", "site.js"))).hexdigest()[:8]

def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(text)

def slugify(s):
    return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-").replace("--", "-")[:60]

ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO_T = '''<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6f52e8"/><stop offset="1" stop-color="#ff8a5c"/></linearGradient></defs>
<rect x="2" y="2" width="60" height="60" rx="18" fill="url(#lg{u})"/><path d="M14 22l8 22 10-16 10 16 8-22" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<circle class="tw" cx="50" cy="14" r="3.4" fill="#fff"/></svg>'''
_n=[0]
def logo():
    _n[0]+=1
    return LOGO_T.replace('{u}', str(_n[0]))

# ---------- illustrations (animated SVG drawn here) ----------
def illo(a):
    c, c2, ink = a["color"], a["color2"], a["ink"]
    s = a["slug"]
    stars = f'<g fill="{c2}"><circle class="tw" cx="40" cy="50" r="4"/><circle class="tw tw2" cx="380" cy="70" r="5"/><circle class="tw tw3" cx="360" cy="260" r="3.5"/><circle class="tw tw2" cx="60" cy="250" r="3"/></g>'
    if s == "wagebird":
        body = f'''<circle cx="170" cy="170" r="108" fill="{c}" opacity=".14"/>
<circle cx="170" cy="170" r="86" fill="#fff" stroke="{c}" stroke-width="10"/>
<g stroke="{ink}" stroke-width="5" stroke-linecap="round"><line x1="170" y1="100" x2="170" y2="110"/><line x1="240" y1="170" x2="230" y2="170"/><line x1="170" y1="240" x2="170" y2="230"/><line x1="100" y1="170" x2="110" y2="170"/></g>
<g class="rot" style="transform-origin:170px 170px;transform-box:view-box;animation-duration:8s"><line x1="170" y1="170" x2="170" y2="112" stroke="{c}" stroke-width="7" stroke-linecap="round"/></g>
<g class="rot" style="transform-origin:170px 170px;transform-box:view-box;animation-duration:48s"><line x1="170" y1="170" x2="212" y2="170" stroke="{ink}" stroke-width="8" stroke-linecap="round"/></g>
<circle cx="170" cy="170" r="9" fill="{c2}"/>
<g>{''.join(f'<ellipse cx="330" cy="{280-i*16}" rx="40" ry="11" fill="{c2}" stroke="#c98f00" stroke-width="3"/>' for i in range(4))}</g>
<g class="drop"><ellipse cx="330" cy="200" rx="40" ry="11" fill="{c2}" stroke="#c98f00" stroke-width="3"/><text x="330" y="206" font-size="16" font-weight="800" text-anchor="middle" fill="#8a6200">$</text></g>
<g class="fly"><g transform="translate(250 70)"><ellipse cx="0" cy="0" rx="26" ry="20" fill="{c}"/><circle cx="18" cy="-12" r="13" fill="{c}"/><circle class="blink" cx="22" cy="-14" r="3" fill="#fff"/><path d="M30-10l12 4-12 4z" fill="{c2}"/><path class="wing" d="M-12-4c6-22 24-24 28-8z" fill="{ink}"/></g></g>'''
    elif s == "tipwell":
        body = f'''<rect x="120" y="70" width="180" height="26" rx="10" fill="{ink}"/>
<path d="M130 96h160v170a26 26 0 0 1-26 26H156a26 26 0 0 1-26-26z" fill="#fff" stroke="{c}" stroke-width="8"/>
<rect class="fill" x="140" y="150" width="140" height="132" rx="18" fill="{c2}" opacity=".9"/>
<path d="M150 170q60 18 120 0" fill="none" stroke="#fff" stroke-width="5" opacity=".5"/>
<g class="drop"><circle cx="210" cy="40" r="20" fill="{c2}" stroke="#b98a00" stroke-width="4"/><text x="210" y="47" font-size="20" font-weight="900" text-anchor="middle" fill="#7a5a00">$</text></g>
<g class="drop d2"><circle cx="170" cy="30" r="14" fill="{c}"/><text x="170" y="36" font-size="15" font-weight="900" text-anchor="middle" fill="#fff">$</text></g>
<g class="drop d3"><circle cx="252" cy="26" r="12" fill="{c2}" stroke="#b98a00" stroke-width="3"/></g>
<g class="fl"><rect x="318" y="180" width="70" height="44" rx="8" fill="{c}"/><circle cx="353" cy="202" r="11" fill="none" stroke="#fff" stroke-width="4"/></g>
<g class="fl fl2"><rect x="30" y="200" width="70" height="44" rx="8" fill="{ink}"/><rect x="30" y="210" width="70" height="8" fill="{c2}"/></g>'''
    elif s == "wrenchnote":
        body = f'''<path d="M90 230a120 120 0 0 1 240 0" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" opacity=".18"/>
<path d="M90 230a120 120 0 0 1 240 0" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" stroke-dasharray="300 400"/>
<g stroke="{ink}" stroke-width="5" stroke-linecap="round"><line x1="110" y1="230" x2="126" y2="230"/><line x1="210" y1="130" x2="210" y2="146"/><line x1="310" y1="230" x2="294" y2="230"/><line x1="140" y1="160" x2="151" y2="171"/><line x1="280" y1="160" x2="269" y2="171"/></g>
<g class="needle"><line x1="210" y1="230" x2="210" y2="140" stroke="{c2}" stroke-width="8" stroke-linecap="round"/></g>
<circle cx="210" cy="230" r="16" fill="{ink}"/>
<text x="210" y="290" font-size="26" font-weight="900" text-anchor="middle" fill="{ink}">8.6 L/100 km</text>
<g class="fl"><path d="M350 60c-16 22-24 34-24 46a24 24 0 0 0 48 0c0-12-8-24-24-46z" fill="{c2}"/></g>
<g class="fl fl2"><g transform="translate(58 92) rotate(-30)"><rect x="-6" y="-40" width="12" height="70" rx="6" fill="{ink}"/><circle cx="0" cy="-44" r="16" fill="none" stroke="{ink}" stroke-width="10"/></g></g>'''
    elif s == "housetally":
        body = f'''<circle cx="200" cy="175" r="120" fill="{c2}" opacity=".18"/>
<path d="M100 170l100-86 100 86v110H100z" fill="#fff" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>
<path d="M84 180l116-100 116 100" fill="none" stroke="{ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="180" y="220" width="40" height="60" rx="6" fill="{c}"/>
<g class="tally" stroke="{c}" stroke-width="7" stroke-linecap="round"><line x1="128" y1="150" x2="128" y2="200"/><line x1="144" y1="150" x2="144" y2="200"/><line x1="160" y1="150" x2="160" y2="200"/><line x1="176" y1="150" x2="176" y2="200"/><line x1="118" y1="190" x2="186" y2="158"/></g>
<g class="fl"><g transform="translate(290 70) rotate(18)"><path d="M0 0h70l18 24-18 24H0z" fill="{c2}" stroke="#b07a00" stroke-width="3"/><circle cx="12" cy="24" r="6" fill="#fff"/><text x="44" y="31" font-size="18" font-weight="900" text-anchor="middle" fill="{ink}">$</text></g></g>
<g class="fl fl2"><rect x="250" y="200" width="44" height="56" rx="6" fill="#fff" stroke="{ink}" stroke-width="4"/><line x1="260" y1="216" x2="284" y2="216" stroke="{ink}" stroke-width="3"/><line x1="260" y1="228" x2="284" y2="228" stroke="{ink}" stroke-width="3"/><line x1="260" y1="240" x2="276" y2="240" stroke="{ink}" stroke-width="3"/></g>'''
    elif s == "glowshelf":
        body = f'''<circle cx="205" cy="180" r="118" fill="{c2}" opacity=".3"/>
<rect x="150" y="88" width="110" height="34" rx="12" fill="{c}"/>
<rect x="130" y="118" width="150" height="150" rx="40" fill="#fff" stroke="{c}" stroke-width="8"/>
<g class="blink"><circle cx="180" cy="186" r="7" fill="{ink}"/><circle cx="230" cy="186" r="7" fill="{ink}"/></g>
<path d="M190 210q15 14 30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>
<circle cx="166" cy="208" r="9" fill="{c2}"/><circle cx="244" cy="208" r="9" fill="{c2}"/>
<g fill="{c}"><path class="tw" d="M320 80l6 16 16 6-16 6-6 16-6-16-16-6 16-6z"/><path class="tw tw2" d="M86 120l4 11 11 4-11 4-4 11-4-11-11-4 11-4z"/><path class="tw tw3" d="M340 230l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/></g>
<g class="fl"><rect x="48" y="200" width="30" height="62" rx="6" fill="{ink}"/><path d="M50 200l8-34h14l6 34z" fill="{c}"/></g>
<g class="fl fl2"><rect x="316" y="150" width="40" height="64" rx="12" fill="{c2}"/><rect x="326" y="132" width="20" height="20" rx="4" fill="{ink}"/></g>'''
    else:  # stashbird
        body = f'''<circle cx="210" cy="180" r="116" fill="{c}" opacity=".12"/>
<path d="M320 60a34 34 0 1 0 28 54 28 28 0 1 1-28-54z" fill="{c2}"/>
<g><rect x="120" y="150" width="62" height="120" rx="18" fill="#fff" stroke="{c}" stroke-width="7"/><rect class="fill" x="127" y="190" width="48" height="74" rx="12" fill="#fff4e6" stroke="#f3d9b5" stroke-width="2"/><rect x="132" y="130" width="38" height="24" rx="8" fill="{c2}"/></g>
<g><rect x="200" y="170" width="56" height="100" rx="16" fill="#fff" stroke="{c}" stroke-width="7"/><rect class="fill" x="207" y="205" width="42" height="60" rx="10" fill="#fff4e6" stroke="#f3d9b5" stroke-width="2" style="animation-delay:-2s"/><rect x="211" y="152" width="34" height="22" rx="8" fill="{c2}"/></g>
<g class="fl"><rect x="270" y="214" width="104" height="56" rx="12" fill="#e9f3ff" stroke="#a9c8ea" stroke-width="4"/><text x="322" y="248" font-size="14" font-weight="800" text-anchor="middle" fill="#4a6f96">USE NEXT</text></g>
<g class="fly"><g transform="translate(190 86)"><ellipse cx="0" cy="0" rx="28" ry="22" fill="{c}"/><circle cx="20" cy="-14" r="14" fill="{c}"/><circle class="blink" cx="24" cy="-16" r="3" fill="#fff"/><path d="M33-12l12 4-12 4z" fill="#f3b33d"/><path class="wing" d="M-14-4c6-24 26-26 30-8z" fill="{a['ink']}"/></g></g>'''
    return f'<svg class="illo" viewBox="0 0 420 320" role="img" aria-label="{E(a["name"])} illustration">{stars}{body}</svg>'

PROMISE_ICONS = {
 "lock": '<svg viewBox="0 0 48 48"><rect x="8" y="20" width="32" height="22" rx="7" fill="#6f52e8"/><path d="M15 20v-5a9 9 0 0 1 18 0v5" fill="none" stroke="#6f52e8" stroke-width="5"/><circle class="tw" cx="24" cy="31" r="4" fill="#fff"/></svg>',
 "cloud": '<svg viewBox="0 0 48 48"><path class="fl" d="M14 36a9 9 0 0 1-1-18 12 12 0 0 1 23 3 7.5 7.5 0 0 1-1 15z" fill="#ff8a5c"/><path d="M19 28l4 4 8-8" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "plane": '<svg viewBox="0 0 48 48"><circle cx="24" cy="24" r="18" fill="#2fb7a1" opacity=".2"/><path class="fl" d="M8 26l32-12-10 24-5-9z" fill="#2fb7a1"/></svg>',
 "star": '<svg viewBox="0 0 48 48"><path class="rot" d="M24 5l5.6 12 13 1.6-9.6 9 2.5 12.9L24 34l-11.5 6.5L15 27.6l-9.6-9 13-1.6z" fill="#f5b400"/></svg>',
}

def head(title, desc, depth, accent=None, soft=None, ink=None, canon=""):
    r = "../" * depth
    style = f' style="--accent:{accent};--soft:{soft};--accent-ink:{ink}"' if accent else ""
    return f'''<!doctype html>
<html lang="en" class="noscript"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:type" content="website">
<meta name="theme-color" content="{accent or '#6f52e8'}"><link rel="canonical" href="{SITE}{canon}">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{r}assets/site.css?v={VER}">
</head><body{style}><a class="skip" href="#main">Skip to content</a>'''

def topbar(depth, current=None):
    r = "../" * depth
    links = "".join(
        f'<a href="{r}apps/{a["slug"]}/" aria-label="{E(a["name"])}"{" aria-current=page" if a["slug"]==current else ""}><img src="{r}assets/img/{a["slug"]}-icon.png" alt="" width="20" height="20"><span>{E(a["name"])}</span></a>'
        for a in D.APPS)
    return f'<header class="top"><div class="wrap"><a class="logo" href="{r or './'}" aria-label="Widdle Studio Apps home">{logo()}<span class="word">Widdle Studio Apps</span></a><nav class="nav" aria-label="Apps">{links}</nav></div></header>'

def footer(depth):
    r = "../" * depth
    apps = "".join(f'<li><a href="{r}apps/{a["slug"]}/">{E(a["name"])}</a></li>' for a in D.APPS)
    priv = "".join(f'<li><a href="{r}{a["slug"]}/">{E(a["name"])} privacy</a></li>' for a in D.APPS)
    return f'''<footer><div class="wrap cols">
<div><a class="logo" href="{r or './'}">{logo()}<span>Widdle Studio Apps</span></a><p style="margin-top:10px">Calm, private little apps for iPhone and iPad. No accounts, and your data stays on your device.</p>
<p>Questions? <a href="mailto:{D.EMAIL}">{D.EMAIL}</a><br>Made with care by {D.SIGN}.</p></div>
<div><h4>Apps</h4><ul>{apps}<li><a href="{D.READER["site"]}">Widdle Reader</a></li></ul></div>
<div><h4>Privacy</h4><ul>{priv}</ul></div>
</div><div class="wrap" style="margin-top:20px">© 2027 Widdle Studios. Apple, iPhone and iPad are trademarks of Apple Inc.</div></footer>
<script src="{r}assets/site.js?v={VER}"></script></body></html>'''

def faq_block(items, fid, placeholder):
    qs = "".join(
        f'<details id="{fid}-{slugify(q)}"><summary>{E(q)}</summary><div class="ans">{E(a)}</div></details>'
        for q, a in items)
    return f'''<div class="faqtools"><label class="search"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
<input type="search" placeholder="{E(placeholder)}" aria-label="Search the questions" data-faq-search="{fid}"></label></div>
<div class="faq" id="{fid}">{qs}<p class="none">No question matches that. Email us at <a href="mailto:{D.EMAIL}">{D.EMAIL}</a> and we'll help.</p></div>'''

def faq_jsonld(items):
    return '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]
    }).replace("</", "<\\/") + "</script>"

def helpbox(a=None, depth=2):
    name = a["name"] if a else "any of our apps"
    subj = f"?subject={a['name']}%20help" if a else ""
    return f'''<div class="helpbox reveal"><svg viewBox="0 0 72 72" aria-hidden="true"><rect x="6" y="14" width="60" height="44" rx="12" fill="var(--accent,#6f52e8)"/><path d="M10 20l26 20 26-20" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><circle class="tw" cx="60" cy="14" r="7" fill="#f5b400"/></svg>
<div><h3>Need a hand with {E(name)}?</h3><p>Email us. We read every message and usually reply within two working days. Tell us which iPhone or iPad you use and what you were trying to do.</p></div>
<a class="btn primary" href="mailto:{D.EMAIL}{subj}">Email {D.EMAIL}</a></div>'''

# ---------- pages ----------
def app_page(a):
    faq = a["extra_faq"] + D.common_faq(a)
    shots = "".join(
        f'<img class="phone" src="../../assets/img/{a["slug"]}-{s}.jpg" alt="{E(alt)}" width="420" height="912" loading="lazy">'
        for s, alt in zip(a["shots"], a["shot_alt"]))
    steps = "".join(f'<div class="step reveal"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in a["steps"])
    feats = "".join(
        f'<div class="fcard reveal"><span class="em" aria-hidden="true">{em}</span><h3>{E(t)}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in items)}</ul></div>'
        for em, t, items in a["features"])
    pro = "".join(f"<li>{E(x)}</li>" for x in a["pro"])
    note = f'<p class="note">{E(a["note"])}</p>' if a["note"] else ""
    desc = f'{a["store_name"]}. {a["tagline"]} {a["subtitle"]}. FAQs, backups, Pro and support.'
    return head(f'{a["store_name"]} | Widdle Studio Apps', desc, 2, a["color"], a["soft"], a["ink"], f'apps/{a["slug"]}/') + topbar(2, a["slug"]) + f'''
<main id="main">
<section class="apphero"><div class="wrap grid">
<div><img class="icon" src="../../assets/img/{a["slug"]}-icon.png" alt="{E(a["name"])} app icon" width="92" height="92">
<h1>{E(a["tagline"])}</h1>
<p class="lead"><strong>{E(a["store_name"])}</strong>. {E(a["blurb"])}</p>
<span class="chip"><span class="pulse"></span>{E(D.STATUS)}</span>
<div class="cta"><a class="btn primary" href="#faq">Read the FAQ</a><a class="btn ghost" href="#pro">Free and Pro</a><a class="btn ghost" href="../../{a["slug"]}/">Privacy</a></div></div>
<div>{illo(a)}</div></div></section>

<section style="padding-top:10px"><div class="wrap"><div class="phones reveal">{shots}</div></div></section>

<section><div class="wrap"><div class="kicker">How it works</div><h2>Three steps, then it just keeps count.</h2><div class="steps">{steps}</div></div></section>

<section><div class="wrap"><div class="kicker">Features</div><h2>What {E(a["name"])} does</h2><div class="feat">{feats}</div>{note}</div></section>

<section id="pro"><div class="wrap"><div class="kicker">Free and Pro</div><h2>Free to start. Pro when you want more.</h2>
<div class="plans reveal"><div class="plan"><h3>Free</h3><div class="price">$0</div><p>{E(a["free"])}</p><p class="muted" style="margin:0">One small banner ad keeps it free.</p></div>
<div class="plan pro"><svg class="sparkle" viewBox="0 0 40 40" aria-hidden="true"><path class="rot" d="M20 2l4 14 14 4-14 4-4 14-4-14-14-4 14-4z" fill="#fff" opacity=".85"/></svg><h3>{E(a["name"])} Pro</h3><div class="price">{D.PRICE}</div><p class="small">After a 7-day free trial. Bought and managed through the App Store.</p><ul>{pro}</ul>
<p class="small" style="margin-top:12px">Renews yearly unless cancelled at least 24 hours before the period ends. Manage or cancel in your Apple Account settings. <a style="color:#fff" href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Terms of Use</a>.</p></div></div></div></section>

<section id="faq"><div class="wrap"><div class="kicker">FAQ</div><h2>Questions about {E(a["name"])}</h2>{faq_block(faq, "faq-" + a["slug"], "Search questions, like backup or Pro")}</div></section>

<section id="support"><div class="wrap">{helpbox(a)}
<p class="muted" style="margin-top:16px">Read the <a href="../../{a["slug"]}/">{E(a["name"])} privacy policy</a>. Short version: what you enter stays on your device.</p></div></section>
</main>{faq_jsonld(faq)}''' + footer(2)

def support_page(a):
    # The URL Apple has as this app's support URL. Same answers as the app page.
    faq = a["extra_faq"] + D.common_faq(a)
    return head(f'{a["name"]} support | Widdle Studio Apps', f'Help and contact for {a["store_name"]}.', 2, a["color"], a["soft"], a["ink"], f'{a["slug"]}/support/') + topbar(2, a["slug"]) + f'''
<main id="main"><section class="apphero" style="padding-bottom:10px"><div class="wrap">
<img class="icon" src="../../assets/img/{a["slug"]}-icon.png" alt="{E(a["name"])} app icon" width="92" height="92">
<h1>{E(a["name"])} support</h1><p class="lead">{E(a["store_name"])}, by {D.SIGN}.</p></div></section>
<section style="padding-top:10px"><div class="wrap">{helpbox(a)}</div></section>
<section style="padding-top:0"><div class="wrap"><h2>Common questions</h2>{faq_block(faq, "faq-" + a["slug"], "Search questions, like backup or Pro")}
<p style="margin-top:20px"><a class="btn ghost" href="../../apps/{a["slug"]}/">Everything about {E(a["name"])} {ARROW}</a> <a class="btn ghost" href="../">Privacy policy</a></p></div></section></main>''' + footer(2)

def home():
    n = len(D.APPS)
    sats = []
    for i, a in enumerate(D.APPS):
        import math
        ang = 2 * math.pi * i / n - math.pi / 2
        x, y = 40.5 + 40.5 * math.cos(ang), 40.5 + 40.5 * math.sin(ang)
        sats.append(f'<div class="sat" style="left:{x:.2f}%;top:{y:.2f}%"><a href="apps/{a["slug"]}/" aria-label="{E(a["name"])}"><img src="assets/img/{a["slug"]}-icon.png" alt="" width="88" height="88"></a></div>')
    cards = "".join(f'''<a class="appcard reveal" href="apps/{a["slug"]}/" style="--accent:{a["color"]}"><div class="head"><img src="assets/img/{a["slug"]}-icon.png" alt="" width="64" height="64" loading="lazy"><div><h3>{E(a["name"])}</h3><p class="sub">{E(a["subtitle"])}</p></div></div>
<p style="margin:0">{E(a["tagline"])} {E(a["blurb"].split(". ")[0].rstrip("."))}.</p><span class="go">Explore {E(a["name"])} {ARROW}</span></a>''' for a in D.APPS)
    R = D.READER
    cards += f'''<a class="appcard reveal" href="{R["site"]}" style="--accent:{R["color"]}"><div class="head"><img src="{R["icon"]}" alt="" width="64" height="64" loading="lazy"><div><h3>{E(R["name"])}</h3><p class="sub">{E(R["tagline"])}</p></div></div>
<p style="margin:0">{E(R["blurb"])}</p><span class="chip" style="align-self:flex-start">Available now</span><span class="go">Visit Widdle Reader {ARROW}</span></a>'''
    promises = [("lock", "No accounts, ever", "Open the app and start. Nothing to sign up for and nothing to get locked out of."),
                ("cloud", "Backups built in", "Every app backs up on your device each day, and you can save a backup file wherever you like."),
                ("plane", "Works offline", "Log a shift, a fill-up or a pump with no signal at all."),
                ("star", "One simple Pro", f"Each app is free to start. Pro is {D.PRICE} after a 7-day free trial, and removes the ad.")]
    prom = "".join(f'<div class="promise reveal">{PROMISE_ICONS[i]}<h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in promises)
    sky = '''<svg class="sky" viewBox="0 0 100 100" aria-hidden="true"><defs><radialGradient id="g1"><stop offset="0" stop-color="#ff8a5c" stop-opacity=".55"/><stop offset="1" stop-color="#6f52e8" stop-opacity="0"/></radialGradient></defs>
<circle cx="50" cy="50" r="48" fill="url(#g1)"/><circle cx="50" cy="50" r="40.5" fill="none" stroke="currentColor" stroke-opacity=".12" stroke-width=".4" stroke-dasharray="1.2 1.8"/>
<g fill="#f5b400"><circle class="tw" cx="12" cy="18" r=".9"/><circle class="tw tw2" cx="88" cy="22" r="1.1"/><circle class="tw tw3" cx="84" cy="84" r=".8"/><circle class="tw" cx="16" cy="80" r="1"/><circle class="tw tw2" cx="50" cy="4" r=".7"/></g>
<g transform="translate(50 50)"><rect x="-13" y="-13" width="26" height="26" rx="8" fill="#6f52e8"/><path d="M-8-4l3.6 10 4.4-7 4.4 7L8-4" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g></svg>'''
    return head("Widdle Studio Apps: calm, private apps for iPhone and iPad", "Wagebird, Tipwell, Wrenchnote, Housetally, Glowshelf and Stashbird by Widdle Studios. No accounts, your data stays on your device.", 0) + topbar(0) + f'''
<main id="main">
<section class="hero"><div class="blob" style="width:380px;height:380px;background:#6f52e8;left:-120px;top:-80px"></div><div class="blob" style="width:340px;height:340px;background:#ff8a5c;right:-100px;top:120px;animation-delay:-6s"></div>
<div class="wrap grid"><div><span class="chip"><span class="pulse"></span>Six new apps in App Store review</span>
<h1 style="margin-top:16px">Little apps that <span class="grad">keep count</span>, so you don't have to.</h1>
<p class="lead">Hours and pay, tips, your car, your home, your beauty shelf and your milk stash. Each one is calm, private and made for iPhone and iPad. No accounts, and your data stays on your device.</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px"><a class="btn primary" href="#apps">Meet the apps</a><a class="btn ghost" href="#faq">Questions</a></div></div>
<div class="orbit-box">{sky}<div class="ring">{"".join(sats)}</div></div></div></section>

<section id="apps"><div class="wrap"><div class="kicker">The apps</div><h2>Pick one to explore</h2><p class="muted">Each page has features, screenshots, Free and Pro, and answers to common questions.</p><div class="cards">{cards}</div></div></section>

<section><div class="wrap"><div class="kicker">What every app shares</div><h2>Made the same careful way</h2><div class="promises">{prom}</div></div></section>

<section id="faq"><div class="wrap"><div class="kicker">FAQ</div><h2>Questions about Widdle Studio Apps</h2>{faq_block(D.STUDIO_FAQ, "faq-studio", "Search questions, like Android or data")}
<p class="muted" style="margin-top:14px">Each app's page has its own questions too.</p></div></section>

<section><div class="wrap">{helpbox(None)}</div></section>
</main>{faq_jsonld(D.STUDIO_FAQ)}''' + footer(0)

def notfound():
    return head("Page not found | Widdle Studio Apps", "This page isn't here.", 0).replace('<head>', '<head><base href="/widdle-privacy/">') + topbar(0).replace('class="logo" href=""', 'class="logo" href="./"') + f'''
<main id="main"><section class="hero"><div class="wrap" style="text-align:center"><div class="orbit-box" style="width:200px">{logo()}</div><h1>This page wandered off.</h1><p class="lead" style="margin:0 auto 18px">Try the home page, or email {D.EMAIL}.</p><a class="btn primary" href="/widdle-privacy/">Go to Widdle Studio Apps</a></div></section></main>''' + footer(0)

def assets():
    d = os.path.join(OUT, "assets"); os.makedirs(os.path.join(d, "img"), exist_ok=True)
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(HERE, "assets", f), os.path.join(d, f))
    open(os.path.join(d, "favicon.svg"), "w").write(logo().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" '))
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
