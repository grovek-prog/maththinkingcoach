"""Builds the Horizon Map preview into <site>/horizon/.
Usage: python3 horizon/build_horizon.py _site
The curriculum lives in horizon/data.py; the post placements in horizon/lib.py."""
import math, os, re, sys
from html import escape as E
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import L, RINGS, ROUTES, PLANS, coach_prompt
from lib import POSTS, RING_POSTS, SAT, SHELVES, B

OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else "_site", "horizon")
os.makedirs(OUT, exist_ok=True)

INK = "#1B2230"; MUTED = "#4A5262"; BG = "#FAF8F3"; LINE = "#E3DED3"
DARK = "#0E6B63"; MID = "#8ECDC4"; FAR = "#B9A6E3"; EMPTY = "#ECE8DF"; GRADC = "#B4400F"

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Space+Grotesk:wght@500;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FAF8F3}}
a{{color:#0E5A53}}a:hover{{color:#083D38}}
h1,h2,h3{{font-family:'Space Grotesk',Inter,sans-serif}}
</style>
</helmet>
<div style="font-family: Inter, system-ui, sans-serif; color: #1B2230; background: #FAF8F3; min-height: 100vh">
"""
def tail(w, h):
    return f"""</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""

def header():
    return f"""<header style="border-bottom: 1px solid {LINE}; background: #FFFFFF">
<div style="max-width: 1200px; margin: 0 auto; padding: 16px 32px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px">
<a href="Main.dc.html" style="text-decoration: none; color: {INK}; display: flex; align-items: center; gap: 10px">
<svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="13" fill="none" stroke="{DARK}" stroke-width="2.5"></circle><circle cx="16" cy="16" r="7" fill="none" stroke="{DARK}" stroke-width="2.5"></circle><circle cx="16" cy="16" r="2.5" fill="{DARK}"></circle></svg>
<span style="font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 20px">Math Thinking Coach</span>
</a>
<nav aria-label="Main" style="display: flex; flex-wrap: wrap; gap: 4px 20px; font-size: 15px; font-weight: 500">
<a href="Main.dc.html" style="text-decoration: none; padding: 10px 0">The Horizon Map</a>
<a href="Plans.dc.html" style="text-decoration: none; padding: 10px 0">Horizon Plans</a>
<a href="Main.dc.html#routes" style="text-decoration: none; padding: 10px 0">All nine routes</a>
</nav>
<a href="https://maththinkingcoach.substack.com/subscribe" style="text-decoration: none; background: {DARK}; color: #FFFFFF; font-weight: 600; font-size: 15px; padding: 12px 18px; border-radius: 8px">Subscribe free</a>
</div>
</header>
"""
FOOTER = f"""<footer style="border-top: 1px solid {LINE}; margin-top: 40px">
<div style="max-width: 1200px; margin: 0 auto; padding: 28px 32px 40px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 15px; color: #5B6372">
<span>Math Thinking Coach · Keith Grove, Newport, RI · 35 years teaching math</span>
<span>Questions? Reply to any email, or write <a href="mailto:maththinkingcoach@gmail.com">maththinkingcoach@gmail.com</a></span>
</div>
</footer>
"""

# ---------- radial map ----------
CX, CY, R0, RW = 500, 400, 44, 46
def pt(r, a):
    return CX + r * math.sin(a), CY - r * math.cos(a)
def sector(r1, r2, a0, a1):
    x1, y1 = pt(r2, a0); x2, y2 = pt(r2, a1); x3, y3 = pt(r1, a1); x4, y4 = pt(r1, a0)
    return (f"M{x1:.1f},{y1:.1f} A{r2},{r2} 0 0 1 {x2:.1f},{y2:.1f} "
            f"L{x3:.1f},{y3:.1f} A{r1},{r1} 0 0 0 {x4:.1f},{y4:.1f} Z")
def radius(k):  # outer radius of ring k (1..6)
    return R0 + k * RW

def radial(targets=None, labels=True, label=""):
    """targets: dict route id -> ring reached; None = full structure view."""
    n = len(ROUTES); step = 2 * math.pi / n; gap = 0.012
    parts = []
    for i, rt in enumerate(ROUTES):
        a0 = i * step - step / 2 + gap; a1 = a0 + step - 2 * gap
        for k in range(1, 7):
            if targets is None:
                c = DARK if k <= rt["grad"] else (FAR if k >= 5 else MID)
            else:
                t = targets[rt["id"]]
                c = (DARK if k <= rt["grad"] else (FAR if k >= 5 else MID)) if k <= t else EMPTY
            parts.append(f'<path d="{sector(radius(k-1)+1.5, radius(k)-1.5, a0, a1)}" fill="{c}"></path>')
    # graduation horizon outline
    pts = []
    for i, rt in enumerate(ROUTES):
        a0 = i * step - step / 2; a1 = a0 + step; r = radius(rt["grad"])
        pts.append((r, a0, a1))
    d = ""
    for j, (r, a0, a1) in enumerate(pts):
        x0, y0 = pt(r, a0); x1, y1 = pt(r, a1)
        d += (f"M{x0:.1f},{y0:.1f} " if j == 0 else f"L{x0:.1f},{y0:.1f} ") + f"A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} "
    d += "Z"
    parts.append(f'<path d="{d}" fill="none" stroke="{GRADC}" stroke-width="4" stroke-dasharray="10 6" stroke-linejoin="round"></path>')
    parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R0-4}" fill="#FFFFFF" stroke="{LINE}" stroke-width="2"></circle>')
    parts.append(f'<text x="{CX}" y="{CY+6}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-size="17" font-weight="700" fill="{INK}">You</text>')
    if labels:
        for i, rt in enumerate(ROUTES):
            a = i * step; x, y = pt(radius(6) + 26, a)
            s = math.sin(a)
            anchor = "middle" if abs(s) < 0.25 else ("start" if s > 0 else "end")
            dy = 6 if abs(math.cos(a)) < 0.5 else (0 if math.cos(a) > 0 else 14)
            parts.append(f'<text x="{x:.1f}" y="{y+dy:.1f}" text-anchor="{anchor}" font-family="Inter, sans-serif" font-size="19" font-weight="600" fill="{INK}">{E(rt["short"])}</text>')
        # ring numbers along the top-right gap? place small numbers on route 1's left edge
        for k in range(1, 7):
            x, y = pt(radius(k) - RW / 2, 0)
            fc = "#FFFFFF" if k <= ROUTES[0]["grad"] else INK
            parts.append(f'<text x="{x:.1f}" y="{y+6:.1f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="16" font-weight="700" fill="{fc}">{k}</text>')
    vb = "-60 0 1120 800" if labels else "140 40 720 720"
    return (f'<svg viewBox="{vb}" style="width: 100%; height: auto; display: block" role="img" aria-label="{E(label)}">'
            + "".join(parts) + "</svg>")

def legend():
    def sw(c, t, dashed=False):
        box = (f'<span style="width: 28px; height: 0; border-top: 4px dashed {GRADC}; display: inline-block"></span>' if dashed
               else f'<span style="width: 18px; height: 18px; border-radius: 4px; background: {c}; display: inline-block"></span>')
        return f'<span style="display: inline-flex; align-items: center; gap: 8px">{box}{t}</span>'
    return (f'<div style="display: flex; flex-wrap: wrap; gap: 10px 22px; font-size: 15px; color: {MUTED}">'
            + sw(DARK, "Required for everyone") + sw(MID, "Career &amp; college rings") + sw(FAR, "Advanced rings 5–6")
            + sw(None, "Graduation horizon", True) + "</div>")


def libblock(rid, k):
    slugs = RING_POSTS.get((rid, k), [])
    if not slugs:
        return ""
    items = "".join(
        f'<li style="font-size: 15px; line-height: 1.5"><a href="{B}{s}.html">{E(POSTS[s])}</a>'
        + (' <span style="font-size: 13px; font-weight: 600; color: #5B6372">· SAT skill</span>' if s in SAT else "")
        + "</li>" for s in slugs)
    return (f'<div style="margin: -6px 24px 22px; padding: 14px 16px; border-radius: 12px; background: #FCF3E3">'
            f'<p style="margin: 0 0 6px; font-size: 14px; font-weight: 600; color: #6B3A00">From the Math Thinking Coach library</p>'
            f'<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px">{items}</ul></div>')

def shelves():
    h = f"""<section id="library" aria-labelledby="libh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="libh" style="margin: 0 0 6px; font-size: 28px">The library: every post has a place</h2>
<p style="margin: 0 0 18px; font-size: 16px; color: {MUTED}">Posts that teach a skill sit on their ring inside each route. These shelves hold what every route shares.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 16px">"""
    for name, desc, slugs in SHELVES:
        items = "".join(f'<li style="font-size: 15px; line-height: 1.45"><a href="{B}{s}.html">{E(POSTS[s])}</a></li>' for s in slugs)
        h += f"""<div style="background: #FFFFFF; border: 1px solid {LINE}; border-radius: 14px; padding: 22px">
<h3 style="margin: 0 0 4px; font-size: 20px">{E(name)}</h3>
<p style="margin: 0 0 10px; font-size: 15px; color: {MUTED}">{E(desc)}</p>
<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 4px">{items}</ul>
</div>"""
    return h + "</div></section>"

# ---------- Main ----------
def main():
    h = HEAD.format(title="Math Thinking Coach — The Horizon Map") + header()
    h += f"""<section style="max-width: 1200px; margin: 0 auto; padding: 64px 32px 8px">
<p style="margin: 0 0 12px; font-size: 14px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #0E5A53">Grades 6–12 · Every route open to everyone, always</p>
<h1 style="margin: 0; font-size: 60px; line-height: 1.05; font-weight: 700; max-width: 900px">How far will you see?</h1>
<p style="margin: 20px 0 0; font-size: 20px; line-height: 1.55; color: {MUTED}; max-width: 760px">Nine routes lead out from where you stand: nine big ideas in mathematics. Every student travels every route at least to the graduation horizon. Beyond it, you choose where to go farther, and the farther you go, the more of the world you can see.</p>
</section>
<section aria-label="The Horizon Map" style="max-width: 1200px; margin: 0 auto; padding: 16px 32px 8px; display: flex; flex-wrap: wrap; gap: 32px; align-items: center">
<div style="flex: 999 1 560px; min-width: 0; background: #FFFFFF; border: 1px solid {LINE}; border-radius: 20px; padding: 16px">
{radial(None, True, "Radial map of nine math routes, each with six rings. The graduation horizon, a dashed line, sits at ring 2, 3 or 4 depending on the route.")}
</div>
<div style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 18px">
<h2 style="margin: 0; font-size: 26px">Read the map</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.55; color: {MUTED}">Each slice is a <strong style="color: {INK}">route</strong>. Each band moving outward is a <strong style="color: {INK}">ring</strong>, from 1 at the center to 6 at the edge. Every ring has three or four problems.</p>
<p style="margin: 0; font-size: 17px; line-height: 1.55; color: {MUTED}">The dashed line is the <strong style="color: {INK}">graduation horizon</strong>. Money goes one ring farther than the rest, because that is where people get taken advantage of.</p>
{legend()}
<a href="Plans.dc.html" style="align-self: flex-start; text-decoration: none; background: {DARK}; color: #FFFFFF; font-weight: 600; font-size: 16px; padding: 14px 20px; border-radius: 10px">See the horizon plans →</a>
</div>
</section>
"""
    # rings explainer
    h += f"""<section aria-labelledby="ringsh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="ringsh" style="margin: 0 0 16px; font-size: 28px">The six rings, on every route</h2>
<ol style="list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px">"""
    for k, (nm, view) in enumerate(RINGS, 1):
        bg = DARK if k <= 3 else (FAR if k >= 5 else MID)
        fg = "#FFFFFF" if k <= 3 else INK
        h += f"""<li style="background: {bg}; color: {fg}; border-radius: 12px; padding: 16px 18px"><span style="display: block; font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase">Ring {k}</span><strong style="display: block; font-family: 'Space Grotesk', sans-serif; font-size: 20px; margin: 4px 0 6px">{E(nm)}</strong><span style="font-size: 15px; line-height: 1.45">{E(view)}</span></li>"""
    h += "</ol></section>"
    # routes grid
    h += f"""<section id="routes" aria-labelledby="routesh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="routesh" style="margin: 0 0 6px; font-size: 28px">Choose a route</h2>
<p style="margin: 0 0 18px; font-size: 16px; color: {MUTED}">Start anywhere. You'll travel all nine.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 16px">"""
    for rt in ROUTES:
        bar = "".join(f'<span style="flex: 1; height: 10px; border-radius: 3px; background: {DARK if k <= rt["grad"] else (FAR if k >= 5 else MID)}"></span>' for k in range(1, 7))
        h += f"""<a href="Route{rt['id']}.dc.html" style="text-decoration: none; color: inherit; background: #FFFFFF; border: 1px solid {LINE}; border-radius: 14px; padding: 22px; display: flex; flex-direction: column; gap: 10px">
<h3 style="margin: 0; font-size: 22px; color: {INK}">{E(rt['name'])}</h3>
<p style="margin: 0; font-size: 15px; line-height: 1.5; color: {MUTED}">{E(rt['why'])}</p>
<div style="display: flex; gap: 4px" aria-hidden="true">{bar}</div>
<span style="font-size: 14px; font-weight: 600; color: #0E5A53">Graduation horizon: ring {rt['grad']} · Enter route →</span>
</a>"""
    h += "</div></section>"
    # how it works
    steps = [("Travel every route", "Every student explores all nine routes. No one is sorted out of any idea."),
             ("Reach the graduation horizon", "Everyone reaches the dashed line on every route: the math a citizen needs so no one can take advantage of them."),
             ("Choose where to go farther", "Pick routes to push toward rings 5 and 6, on your own or because a program requires it. Calculus lives on the Nonlinear Change route; it's one destination, not the only ladder."),
             ("Bring an AI coach", "Every ring has a ready-made prompt. Paste it into Claude and it coaches you through the three problems: hints, not answers."),
             ("Re-plan every quarter", "A counselor meets each student at least quarterly to review their map and adjust goals. Every route stays open at all times.")]
    h += f"""<section aria-labelledby="howh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="howh" style="margin: 0 0 16px; font-size: 28px">How it works</h2>
<ol style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 16px">"""
    for i, (t, d) in enumerate(steps, 1):
        h += f"""<li style="background: #FFFFFF; border: 1px solid {LINE}; border-radius: 14px; padding: 22px"><span style="display: inline-flex; width: 36px; height: 36px; border-radius: 50%; background: #D7EEEA; color: #08332F; font-weight: 700; align-items: center; justify-content: center">{i}</span><h3 style="margin: 12px 0 6px; font-size: 20px">{t}</h3><p style="margin: 0; font-size: 15px; line-height: 1.55; color: {MUTED}">{d}</p></li>"""
    h += f"""</ol>
<p style="margin: 24px 0 0; font-size: 15px; color: {MUTED}">Before the map: <strong style="color: {INK}">Math Explorers (K–5)</strong>, built on youcubed tasks, is where everyone learns to stand on the center. Test Readiness (SAT/PSAT, GED) stays a resource shelf, keyed to the rings.</p>
</section>"""
    h += shelves()
    h += FOOTER + tail(1280, 4300)
    return h

# ---------- Route pages ----------
def route_page(rt):
    h = HEAD.format(title=f"Math Thinking Coach — {rt['name']}") + header()
    h += f"""<section style="max-width: 1200px; margin: 0 auto; padding: 56px 32px 16px">
<a href="Main.dc.html#routes" style="font-size: 15px; font-weight: 500">← All routes</a>
<p style="margin: 20px 0 10px; font-size: 14px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #0E5A53">Route · {E(rt['pillar'])}</p>
<h1 style="margin: 0; font-size: 52px; line-height: 1.08">{E(rt['name'])}</h1>
<p style="margin: 16px 0 0; font-size: 19px; line-height: 1.55; color: {MUTED}; max-width: 780px">{E(rt['why'])}</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px">
<span style="background: {DARK}; color: #FFFFFF; font-size: 15px; font-weight: 600; padding: 8px 14px; border-radius: 999px">Graduation horizon: ring {rt['grad']}</span>
<span style="background: {FAR}; color: {INK}; font-size: 15px; font-weight: 600; padding: 8px 14px; border-radius: 999px">Advanced: rings 5–6</span>
</div>
</section>
<section aria-label="Rings" style="max-width: 1200px; margin: 0 auto; padding: 16px 32px 8px; display: flex; flex-direction: column; gap: 20px">
"""
    for k, (focus, probs) in enumerate(rt["rings"], 1):
        nm, view = RINGS[k - 1]
        req = k <= rt["grad"]
        bg = DARK if req else (FAR if k >= 5 else MID)
        fg = "#FFFFFF" if req else INK
        tag = "Required for everyone" if req else ("Advanced" if k >= 5 else "Career &amp; college")
        h += f"""<article style="background: #FFFFFF; border: 1px solid {LINE}; border-radius: 16px; overflow: hidden">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; padding: 18px 24px; background: {bg}; color: {fg}">
<span style="font-family: 'Space Grotesk', sans-serif; font-size: 34px; font-weight: 700; line-height: 1">{k}</span>
<div style="flex: 1 1 300px; min-width: 0">
<h2 style="margin: 0; font-size: 22px">Ring {k} · {E(nm)}: {E(focus)}</h2>
<p style="margin: 2px 0 0; font-size: 15px">From here you can see: {E(view.lower()[0] + view[1:])}</p>
</div>
<span style="font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase">{tag}</span>
</div>
<ol style="list-style: none; margin: 0; padding: 20px 24px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px">"""
        for j, (txt, lk) in enumerate(probs, 1):
            lab, url = L[lk]
            h += f"""<li style="border: 1px solid {LINE}; border-radius: 12px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; background: {BG}">
<span style="font-size: 13px; font-weight: 600; color: #5B6372">Problem {k}.{j}</span>
<p style="margin: 0; font-size: 16px; line-height: 1.5">{E(txt)}</p>
<a href="{E(url)}" style="margin-top: auto; font-size: 14px; font-weight: 600">{E(lab)} →</a>
</li>"""
        h += f"""</ol>
<div style="margin: 0 24px 22px; border: 1px solid #C9DFDB; border-radius: 12px; background: #F1F8F6">
<p style="margin: 0; padding: 12px 16px; border-bottom: 1px solid #C9DFDB; font-size: 14px; font-weight: 600; color: #08332F">AI coach prompt · copy into Claude or any AI chat, then work the problems together</p>
<p style="margin: 0; padding: 14px 16px; font-size: 14px; line-height: 1.55; white-space: pre-wrap; font-family: ui-monospace, Menlo, Consolas, monospace; color: #1B2230">{E(coach_prompt(rt, k))}</p>
</div>{libblock(rt["id"], k)}
</article>
"""
        if k == rt["grad"]:
            h += f"""<div role="note" style="display: flex; align-items: center; gap: 14px; color: {GRADC}; font-weight: 700; font-size: 16px"><span style="flex: 1; border-top: 4px dashed {GRADC}"></span>Graduation horizon: everyone reaches here<span style="flex: 1; border-top: 4px dashed {GRADC}"></span></div>
"""
    h += "</section>" + FOOTER + tail(1280, 6000)
    return h

# ---------- Plans ----------
def plans():
    gradmap = {r["id"]: r["grad"] for r in ROUTES}
    h = HEAD.format(title="Math Thinking Coach — Horizon Plans") + header()
    h += f"""<section style="max-width: 1200px; margin: 0 auto; padding: 56px 32px 16px">
<p style="margin: 0 0 12px; font-size: 14px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #0E5A53">For students, families, and counselors</p>
<h1 style="margin: 0; font-size: 52px; line-height: 1.08">Every future has a shape.</h1>
<p style="margin: 16px 0 0; font-size: 19px; line-height: 1.55; color: {MUTED}; max-width: 800px">These are starting plans, not tracks. Each shows how far along each route a student aims to travel. A counselor and student pick one, adjust it, and revisit it at least once a quarter. Any student can go farther on any route at any time.</p>
<div style="margin-top: 20px">{legend()}</div>
</section>
<section aria-label="Plan shapes" style="max-width: 1200px; margin: 0 auto; padding: 16px 32px 8px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">
"""
    for nm, desc, t in PLANS:
        tg = gradmap if t == "grad" else t
        h += f"""<article style="background: #FFFFFF; border: 1px solid {LINE}; border-radius: 14px; padding: 18px; display: flex; flex-direction: column; gap: 8px">
{radial(tg, False, nm + " plan shape")}
<h2 style="margin: 4px 0 0; font-size: 20px">{E(nm)}</h2>
<p style="margin: 0; font-size: 15px; line-height: 1.5; color: {MUTED}">{E(desc)}</p>
</article>"""
    h += "</section>"
    # table
    h += f"""<section aria-labelledby="tblh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="tblh" style="margin: 0 0 6px; font-size: 28px">Target rings by plan</h2>
<p style="margin: 0 0 16px; font-size: 16px; color: {MUTED}">Rings 5 and 6 (shaded purple) are the advanced path for future engineers, scientists, and researchers.</p>
<div style="overflow-x: auto; border: 1px solid {LINE}; border-radius: 14px; background: #FFFFFF">
<table style="border-collapse: collapse; width: 100%; min-width: 980px; font-size: 15px">
<thead><tr><th scope="col" style="text-align: left; padding: 14px 16px; border-bottom: 2px solid {LINE}">Route</th>"""
    for nm, _, _ in PLANS:
        h += f'<th scope="col" style="text-align: center; padding: 14px 8px; border-bottom: 2px solid {LINE}; font-size: 13px; line-height: 1.3">{E(nm)}</th>'
    h += "</tr></thead><tbody>"
    for rt in ROUTES:
        h += f'<tr><th scope="row" style="text-align: left; padding: 12px 16px; border-bottom: 1px solid {LINE}; font-weight: 600"><a href="Route{rt["id"]}.dc.html" style="text-decoration: none">{E(rt["name"])}</a></th>'
        for nm, _, t in PLANS:
            v = rt["grad"] if t == "grad" else t[rt["id"]]
            bg = DARK if v <= rt["grad"] else (FAR if v >= 5 else MID)
            fg = "#FFFFFF" if v <= rt["grad"] else INK
            h += f'<td style="text-align: center; padding: 8px; border-bottom: 1px solid {LINE}"><span style="display: inline-flex; width: 34px; height: 34px; border-radius: 8px; background: {bg}; color: {fg}; font-weight: 700; align-items: center; justify-content: center">{v}</span></td>'
        h += "</tr>"
    total = lambda t: sum((r["grad"] if t == "grad" else t[r["id"]]) for r in ROUTES)
    h += f'<tr><th scope="row" style="text-align: left; padding: 12px 16px; font-weight: 600">Total rings</th>'
    for nm, _, t in PLANS:
        h += f'<td style="text-align: center; padding: 8px; font-weight: 600">{total(t)}</td>'
    h += "</tr></tbody></table></div></section>"
    # quarterly cycle
    cyc = [("Look at the map", "Student and counselor review which rings are complete on each route."),
           ("Talk about the future", "What's the student curious about now? Plans change, and that's expected."),
           ("Set the next quarter's rings", "Choose 2–4 rings to complete, at least one below the graduation horizon until all are done."),
           ("Write it down", "The student keeps their map; families see it; teachers know the targets.")]
    h += f"""<section aria-labelledby="qh" style="max-width: 1200px; margin: 0 auto; padding: 48px 32px 8px">
<h2 id="qh" style="margin: 0 0 16px; font-size: 28px">The quarterly counselor check-in</h2>
<ol style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px">"""
    for i, (t, d) in enumerate(cyc, 1):
        h += f"""<li style="background: #FFFFFF; border: 1px solid {LINE}; border-radius: 14px; padding: 22px"><span style="display: inline-flex; width: 36px; height: 36px; border-radius: 50%; background: #D7EEEA; color: #08332F; font-weight: 700; align-items: center; justify-content: center">{i}</span><h3 style="margin: 12px 0 6px; font-size: 20px">{t}</h3><p style="margin: 0; font-size: 15px; line-height: 1.55; color: {MUTED}">{d}</p></li>"""
    h += "</ol></section>" + FOOTER + tail(1280, 2900)
    return h

files = {"Main.dc.html": main(), "Plans.dc.html": plans()}
for rt in ROUTES:
    files[f"Route{rt['id']}.dc.html"] = route_page(rt)

def name(b):
    b = b.replace(".dc.html", "")
    if b == "Main": return "index.html"
    if b == "Plans": return "plans.html"
    return "route-" + b[5:].lower() + ".html"

BANNER = '<div style="background:#1B2230;color:#F3F1EA;font:500 14px/1.5 Inter,system-ui,sans-serif;padding:10px 20px;text-align:center">Preview of a new structure for Math Thinking Coach. The current site is at <a href="../index.html" style="color:#9FDCD3">maththinkingcoach.org</a>.</div>'
for fn, s in files.items():
    helmet = re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1)
    s = s.replace('<script src="./support.js"></script>',
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<meta name="color-scheme" content="light">' + helmet)
    s = re.sub(r"<x-dc>\s*<helmet>.*?</helmet>", BANNER, s, flags=re.S)
    s = s.replace("</x-dc>", "")
    s = re.sub(r'<script type="text/x-dc".*?</script>\s*', "", s, flags=re.S)
    for other in files:
        s = s.replace(other, name(other))
    open(os.path.join(OUT, name(fn)), "w", encoding="utf-8").write(s)
print(f"Built {len(files)} Horizon Map pages into {OUT}")
