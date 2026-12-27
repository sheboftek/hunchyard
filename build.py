"""Builds the public Hunchyard pages. Run: python3 build.py"""
import math, pathlib, random, re
WM = pathlib.Path("wordmark.svg").read_text()
MAIL = ""          # the public address, once there is one
ISSUES = "https://github.com/sheboftek/hunchyard/issues/new"
DATE = "27 December 2026"
APP = "https://app.hunchyard.ducta.ai/"      # the application itself, behind a sign-in
def ring(seed, w=9):
    r = random.Random(seed); n = 34; a0 = -2.2 + r.uniform(-.3, .3); p = []
    for i in range(n + 1):
        k = i / n; a = a0 + k * 1.12 * 2 * math.pi; q = 1 + .035 * math.sin(a * 2 + .2) - .05 * k + r.uniform(-.008, .008); c, s = math.cos(a), math.sin(a)
        p.append((50 + math.copysign(abs(c) ** .62, c) * q * 47, 50 + math.copysign(abs(s) ** .62, s) * q * 47))
    d = f"M{p[0][0]:.1f} {p[0][1]:.1f}" + "".join(f"Q{x:.1f} {y:.1f} {(x+a)/2:.1f} {(y+b)/2:.1f}" for (x, y), (a, b) in zip(p[1:-1], p[2:]))
    return f'<svg class="wax ring" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" vector-effect="non-scaling-stroke" style="stroke-width:{w}px"/></svg>'
TICK = '<svg class="wax tick" viewBox="0 0 40 34" aria-hidden="true"><path d="M4 18Q10 22 14 29Q21 14 37 3"/></svg>'
GRAIN = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="wax" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".62" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" result="d"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -2.2 2.02" result="h"/><feComposite in="d" in2="h" operator="in"/></filter></svg>'
COVERS = [("c1", "Three coats.<br>One winter."), ("c2", "What the<br>second meeting<br>is for"), ("c3", "Say the<br>price first"), ("c4", "Lunch<br>in ten<br>minutes"), ("c5", "Read this<br>before you<br>sign"), ("c6", "A quiet<br>Sunday")]
cover = lambda k: f'<span class="cover {COVERS[k][0]}" aria-hidden="true"><b>{COVERS[k][1]}</b></span>'
def frame(k, t, mark=""): return f'<div class="fr{" out" if t == "Posted" else ""}"><span class="ph">{cover(k) if k is not None else "<span class=add>+</span>"}{mark}</span><small>{t}</small></div>'
FILM = f'''<div class="film" role="img" aria-label="Example of a week in Hunchyard: one post is out, the next one is circled, approved posts have a tick, and free places have a plus."><p class="nm">Your week</p><div class="days">
<div><b>Today</b><div>{frame(1,"Posted")}{frame(0,"9:30 PM",ring(3,4))}</div></div><div><b>Tuesday</b><div>{frame(2,"4 AM",TICK)}{frame(3,"9:30 PM",TICK)}</div></div><div><b>Wednesday</b><div>{frame(4,"4 AM",TICK)}{frame(None,"9:30 PM")}</div></div><div><b>Thursday</b><div>{frame(5,"4 AM",TICK)}{frame(None,"9:30 PM")}</div></div><div><b>Friday</b><div>{frame(None,"4 AM")}{frame(None,"9:30 PM")}</div></div></div></div>'''
def page(file, title, desc, body, cls=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{n}</a>' for h, n in (("index.html", "Product"), ("privacy.html", "Privacy<i> Policy</i>"), ("terms.html", "Terms<i> of Service</i>"), ("contact.html", "Contact")))
    pathlib.Path(file).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta name="theme-color" content="#fbfdfe"><link rel="preload" href="fonts/display.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="site.css"></head><body class="{cls}">{GRAIN}<a class="skip" href="#main">Go to the page</a>
<header><a class="wm" href="index.html" aria-label="Hunchyard">{WM}</a><nav aria-label="Pages">{nav}</nav></header><main id="main">{body}</main>
<footer><p>Hunchyard is commercial software for creator teams.</p><nav aria-label="Legal"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a><a href="contact.html">Contact</a></nav><p>© 2026 Hunchyard. Instagram and TikTok are trademarks of their owners. Hunchyard is not affiliated with them.</p></footer></body></html>''')
say = f'<a href="mailto:{MAIL}">{MAIL}</a>' if MAIL else '<a href="contact.html">the contact page</a>'
exec(pathlib.Path("content.py").read_text())
