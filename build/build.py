#!/usr/bin/env python3
"""Build the Math Thinking Coach static site from a Substack export.

Usage: python3 build/build.py content _site

New posts that arrive from the Substack feed are placed automatically when their
slug matches a known series; otherwise they appear under "Latest" and in
"All posts". To put a post in a section, add it to content/sections.json, e.g.
  {"my-new-post": ["thinking-with-numbers", null],
   "youcubed-task-9-x": ["thinking-with-numbers", "the-youcubed-portal"]}
"""
import csv, html, json, re, shutil, sys
from datetime import datetime
from pathlib import Path
from bs4 import BeautifulSoup, Comment

EXPORT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
HERE = Path(__file__).parent
SITE = "Math Thinking Coach"
TAGLINE = "Curiosity, creativity, confidence, and the belief that everyone can learn math."
EMAIL = "maththinkingcoach@gmail.com"

# ---------------------------------------------------------------- metadata
# Substack-only pages: the website has its own section pages for these
SKIP = {"thinking-with-numbers-overview", "thinking-with-ai-overview", "thinking-habits-overview"}
posts = {}
for row in csv.DictReader(open(EXPORT / "posts.csv", encoding="utf-8")):
    pid, slug = row["post_id"].split(".", 1)
    if row["is_published"] != "true":
        continue
    if slug in SKIP:
        continue
    posts[slug] = dict(
        slug=slug, id=pid, title=row["title"].strip(), subtitle=row["subtitle"].strip(),
        date=row["post_date"][:10], type=row["type"],
        file=EXPORT / "posts" / f"{row['post_id']}.html",
    )

SAT_SKILLS = [
    ("Algebra", ["skill-of-the-week-linear-equations", "linear-functions", "linear-equations-in-two-variables",
                 "systems-of-two-linear-equations-in", "linear-inequalities-in-one-or-two"]),
    ("Advanced Math", ["equivalent-expressions", "nonlinear-equations-in-one-variable", "nonlinear-functions"]),
    ("Problem-Solving & Data Analysis", ["ratios-rates-proportional-relationships", "percentages",
        "one-variable-data-distributions-and", "two-variable-data-models-and-scatterplots",
        "probability-and-conditional-probability", "inference-from-sample-statistics",
        "evaluating-statistical-claims-observational"]),
    ("Geometry & Trigonometry", ["area-and-volume", "lines-angles-and-triangles",
        "right-triangles-and-trigonometry", "circles"]),
]
PILLARS = [s for s in posts if s.startswith("pillar-")]
PILLARS.sort()
TASKS = sorted([s for s in posts if s.startswith("youcubed-task-")], key=lambda s: int(s.split("-")[2]))

# Short display names for portals
PORTALS = {
    "the-math-schools-skip": dict(name="Ted Dintersmith", short="Dintersmith", mono="TD", color="#b4532a"),
    "the-youcubed-portal": dict(name="youcubed", short="youcubed", mono="yc", color="#6a4c93"),
    "the-brilliant-portal": dict(name="Brilliant", short="Brilliant", mono="Br", color="#2a7f62"),
    "the-desmos-portal": dict(name="Desmos", short="Desmos", mono="Dm", color="#2d6a9f"),
    "the-ted-ed-portal": dict(name="TED-Ed", short="TED-Ed", mono="TE", color="#c0392b"),
    "the-satpsat-portal": dict(name="SAT / PSAT", short="SAT/PSAT", mono="SAT", color="#1f4e79"),
    "the-khan-academy-portal": dict(name="Khan Academy", short="Khan Academy", mono="KA", color="#14805e"),
    "the-ged-portal": dict(name="GED", short="GED", mono="GED", color="#8a5a00"),
    "the-ixl-portal": dict(name="IXL", short="IXL", mono="IXL", color="#5b6b2e"),
    "the-tim-urban-portal": dict(name="Tim Urban", short="Tim Urban", mono="TU", color="#3b2f5c"),
}
TWN_PORTALS = ["the-math-schools-skip", "the-youcubed-portal", "the-brilliant-portal", "the-desmos-portal", "the-ted-ed-portal"]
TR_PORTALS = ["the-satpsat-portal", "the-khan-academy-portal", "the-ged-portal", "the-ixl-portal"]
TWN_POSTS = ["the-penny-that-beat-10000", "when-99-accurate-means-about-9-likely",
             "ten-math-problems-every-citizen-should", "multiplication-facts-protocol-for"]
AI_POSTS = ["thinking-with-ai", "three-tools-for-thinking-with-ai", "ai-in-2027-are-we-preparing-students"]
HABIT_POSTS = ["how-do-we-decide-what-is-true", "the-dunning-kruger-effect"]
URBAN_PARTS = ["whats-our-problem-the-big-picture", "whats-our-problem-the-ladder", "whats-our-problem-the-liberal-games",
    "whats-our-problem-politics-on-the-ladder", "whats-our-problem-the-downward-spiral", "whats-our-problem-rise-of-the-red-golem",
    "whats-our-problem-social-justice-high-and-low", "whats-our-problem-the-tale-of-king-mustache",
    "whats-our-problem-how-to-conquer-a-college", "whats-our-problem-the-digital-cudgel",
    "whats-our-problem-how-to-conquer-a-society", "whats-our-problem-changing-course"]
HABIT_PORTALS = ["the-tim-urban-portal"]
TR_PAGES = ["sat", "sat-math", "ged-math", "ged-math-khan-academy-practice-guide"]

SECTIONS = {
    "thinking-with-numbers": "Thinking with Numbers",
    "thinking-with-ai": "Thinking with AI",
    "thinking-habits": "Thinking Habits",
    "test-readiness": "Test Readiness",
}

# slug -> (section, parent_slug or None)
place = {}
for s in TWN_PORTALS + TWN_POSTS: place[s] = ("thinking-with-numbers", None)
for s in PILLARS: place[s] = ("thinking-with-numbers", "the-math-schools-skip")
for s in TASKS: place[s] = ("thinking-with-numbers", "the-youcubed-portal")
for s in AI_POSTS: place[s] = ("thinking-with-ai", None)
for s in HABIT_POSTS: place[s] = ("thinking-habits", None)
for s in HABIT_PORTALS: place[s] = ("thinking-habits", None)
for s in URBAN_PARTS: place[s] = ("thinking-habits", "the-tim-urban-portal")
for s in TR_PORTALS: place[s] = ("test-readiness", None)
place["sat"] = ("test-readiness", "the-satpsat-portal")
place["sat-math"] = ("test-readiness", "the-satpsat-portal")
for _, skills in SAT_SKILLS:
    for s in skills: place[s] = ("test-readiness", "sat-math")
place["ged-math"] = ("test-readiness", "the-ged-portal")
place["ged-math-khan-academy-practice-guide"] = ("test-readiness", "the-ged-portal")
place["test-readiness"] = ("test-readiness", None)
place["start-here"] = (None, None)
# lists may name posts that haven't arrived from Substack yet; keep only those present
for _lst in (TWN_PORTALS, TR_PORTALS, TWN_POSTS, AI_POSTS, HABIT_POSTS, HABIT_PORTALS, URBAN_PARTS):
    _lst[:] = [x for x in _lst if x in posts]
place = {k: v for k, v in place.items() if k in posts or k in SECTIONS}
# manual placements (content/sections.json) override everything above
_over = EXPORT / "sections.json"
if _over.exists():
    for s, v in json.loads(_over.read_text()).items():
        place[s] = (v[0], v[1] if len(v) > 1 else None)
# anything still unplaced: guess from the slug, else leave in "Latest" only
for s in posts:
    if s in place: continue
    if s.startswith("pillar-"): place[s] = ("thinking-with-numbers", "the-math-schools-skip")
    elif s.startswith("youcubed-task-"): place[s] = ("thinking-with-numbers", "the-youcubed-portal")
    else: place[s] = (None, None)
UNPLACED = [s for s in posts if place[s] == (None, None) and s != "start-here"]
for s in posts:
    sec = place[s][0]
    if sec == "thinking-with-numbers" and s not in TWN_PORTALS + TWN_POSTS + PILLARS + TASKS: TWN_POSTS.append(s)
    if sec == "thinking-with-ai" and s not in AI_POSTS: AI_POSTS.append(s)
    if sec == "thinking-habits" and s not in HABIT_POSTS + HABIT_PORTALS + URBAN_PARTS: HABIT_POSTS.append(s)

# downloaded copies of Substack-hosted images and files
_mf = EXPORT / "assets" / "manifest.json"
ASSETS = json.loads(_mf.read_text()) if _mf.exists() else {}
def local_asset(url):
    url = url.replace("&amp;", "&")
    m = re.search(r"/(https?%3A%2F%2F[^/?#\s\"']+)", url)
    if m and "substackcdn.com" in url:
        import urllib.parse
        url = urllib.parse.unquote(m.group(1))
    return f"assets/{ASSETS[url]}" if url in ASSETS else None

def title_of(slug):
    if slug in SECTIONS: return SECTIONS[slug]
    return posts[slug]["title"]

def nice_date(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%B %-d, %Y")

# ---------------------------------------------------------------- link map
LINKMAP = {
    "/t/sat-math": "sat-math.html", "/t/thinking-with-numbers": "thinking-with-numbers.html",
    "/t/ged-math": "ged-math.html", "/t/thinking-with-ai": "thinking-with-ai.html",
    "/t/thinking-habits": "thinking-habits.html", "/t/test-readiness": "test-readiness.html",
    "/about": "about.html", "/archive": "archive.html", "": "index.html", "/": "index.html",
    "/p/sat-math-start-here": "sat.html", "/p/ged-math-start-here": "ged-math.html",
}
unmapped = set()

def map_href(href):
    m = re.match(r"https?://maththinkingcoach\.substack\.com(/[^?#]*)?([?#].*)?$", href)
    if not m:
        return href, True
    path = (m.group(1) or "").rstrip("/")
    frag = m.group(2) or ""
    frag = frag if frag.startswith("#") else ""
    if path.startswith("/p/") and path[3:] in posts:
        return f"{path[3:]}.html{frag}", False
    if path in LINKMAP:
        return LINKMAP[path] + frag, False
    if path.startswith("/api/v1/file/"):
        loc = local_asset(href)
        return (loc, False) if loc else (href, True)  # uploaded file (PDF) still served by Substack
    unmapped.add(href)
    return href, True

# ---------------------------------------------------------------- cleaning
def clean(raw):
    s = BeautifulSoup(raw, "html.parser")
    for c in s.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()
    # images
    for fig in s.select("div.captioned-image-container"):
        img = fig.find("img")
        src = img.get("src") if img else None
        if not src:
            fig.decompose(); continue
        src = local_asset(src) or src
        alt = img.get("alt") or ""
        cap = fig.find("figcaption")
        new = s.new_tag("figure", attrs={"class": "fig"})
        new.append(s.new_tag("img", attrs={"src": src, "alt": alt, "loading": "lazy", "decoding": "async"}))
        if cap and cap.get_text(strip=True):
            fc = s.new_tag("figcaption"); fc.extend(list(cap.contents)); new.append(fc)
        fig.replace_with(new)
    # subscribe widgets and Substack boilerplate
    for el in s.select("div.subscription-widget-wrap-editor, div.subscription-widget-wrap, form"):
        el.decompose()
    for p in s.find_all("p"):
        t = p.get_text(" ", strip=True)
        if re.search(r"Subscribe for free|receive new posts and support my work", t):
            p.decompose()
    # file embeds -> download button
    for fe in s.select("div.file-embed-wrapper"):
        name = fe.select_one(".file-embed-details-h1")
        meta = fe.select_one(".file-embed-details-h2")
        a = fe.select_one("a.file-embed-button")
        p = s.new_tag("p", attrs={"class": "download"})
        link = s.new_tag("a", attrs={"class": "btn", "href": a["href"] if a else "#"})
        link.string = f"⬇ Download: {name.get_text(strip=True) if name else 'file'}"
        p.append(link)
        if meta:
            sm = s.new_tag("span", attrs={"class": "muted"}); sm.string = " " + meta.get_text(strip=True)
            p.append(sm)
        fe.replace_with(p)
    # buttons
    for a in s.select("a.button"):
        a.attrs = {"href": a.get("href", "#"), "class": "btn"}
        txt = a.get_text(" ", strip=True); a.clear(); a.string = txt
    for p in s.select("p.button-wrapper"):
        p.attrs = {"class": "btn-row"}
    # youtube
    for yw in s.select("div.youtube-wrap"):
        ifr = yw.find("iframe")
        if not ifr:
            yw.decompose(); continue
        box = s.new_tag("div", attrs={"class": "video"})
        box.append(s.new_tag("iframe", attrs={"src": ifr["src"], "title": "YouTube video", "loading": "lazy",
                    "allow": "fullscreen; picture-in-picture", "allowfullscreen": "", "frameborder": "0"}))
        yw.replace_with(box)
    for cb in s.select("div.callout-block"):
        cb.attrs = {"class": "callout"}
    # strip data-* attributes and Substack classes
    keep_classes = {"fig", "btn", "btn-row", "download", "muted", "video", "callout"}
    for el in s.find_all(True):
        for k in list(el.attrs):
            if k.startswith("data-") or k in ("style", "id") and el.name not in ("h2", "h3"):
                del el.attrs[k]
        if "class" in el.attrs:
            cls = [c for c in el.get("class", []) if c in keep_classes]
            if cls: el["class"] = cls
            else: del el["class"]
    # links
    for a in s.find_all("a", href=True):
        new, external = map_href(a["href"])
        a["href"] = new
        if external:
            a["target"] = "_blank"; a["rel"] = "noopener"
    # drop empty paragraphs
    for p in s.find_all("p"):
        if not p.get_text(strip=True) and not p.find(["img", "iframe", "a"]):
            p.decompose()
    return str(s)

# ---------------------------------------------------------------- layout
NAV = [
    ("Start Here", "start-here.html", None, None),
    ("Thinking with Numbers", "thinking-with-numbers.html", "thinking-with-numbers",
        [("All of Thinking with Numbers", "thinking-with-numbers.html")] +
        [(f"{PORTALS[p]['name']}" + (" · The Math Schools Skip" if p == "the-math-schools-skip" else ""), f"{p}.html") for p in TWN_PORTALS] +
        [("Tim Urban · What's Our Problem?", "the-tim-urban-portal.html")]),
    ("Thinking with AI", "thinking-with-ai.html", "thinking-with-ai", None),
    ("Thinking Habits", "thinking-habits.html", "thinking-habits",
        [("All of Thinking Habits", "thinking-habits.html"), ("Tim Urban · What's Our Problem?", "the-tim-urban-portal.html")]),
    ("Test Readiness", "test-readiness.html", "test-readiness",
        [("All of Test Readiness", "test-readiness.html"),
         ("SAT / PSAT", "the-satpsat-portal.html"), ("SAT Math Skill Map", "sat-math.html"),
         ("Khan Academy", "the-khan-academy-portal.html"), ("GED", "the-ged-portal.html"),
         ("GED Practice Guide", "ged-math-khan-academy-practice-guide.html"), ("IXL", "the-ixl-portal.html")]),
    ("About", "about.html", "about", None),
]

def nav_html(active):
    items = []
    for label, href, key, sub in NAV:
        cls = ' class="active"' if key and key == active else ""
        if label == "Start Here" and active == "start-here": cls = ' class="active"'
        if sub:
            subs = "".join(f'<li><a href="{h}">{html.escape(l)}</a></li>' for l, h in sub)
            items.append(f'<li class="has-sub"><a href="{href}"{cls}>{html.escape(label)}<span class="caret" aria-hidden="true">▾</span></a>'
                         f'<ul class="sub">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cls}>{html.escape(label)}</a></li>')
    return "".join(items)

import hashlib
CSS_VER = hashlib.md5((HERE / "style.css").read_bytes()).hexdigest()[:8]

def page(title, body, active=None, description=TAGLINE, body_class=""):
    full_title = SITE if title == SITE else f"{title} · {SITE}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css?v={CSS_VER}">
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">∑</span><span>{SITE}</span></a>
    <input type="checkbox" id="navtoggle" class="navtoggle" aria-label="Open menu">
    <label for="navtoggle" class="burger" aria-hidden="true"><span></span><span></span><span></span></label>
    <nav class="site-nav" aria-label="Main"><ul>{nav_html(active)}</ul></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-brand">{SITE}</p>
      <p>{html.escape(TAGLINE)}</p>
    </div>
    <div>
      <p>Written by Keith Grove in Newport, Rhode Island.</p>
      <p>Questions or ideas? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="muted small">Not affiliated with College Board, GED Testing Service, Khan Academy, or any other resource linked here. <a href="archive.html">All posts</a></p>
    </div>
  </div>
</footer>
</body>
</html>
"""

def crumbs(slug):
    sec, parent = place.get(slug, (None, None))
    parts = ['<a href="index.html">Home</a>']
    if sec:
        parts.append(f'<a href="{sec}.html">{SECTIONS[sec]}</a>')
    chain = []
    p = parent
    while p:
        chain.insert(0, p)
        p = place.get(p, (None, None))[1]
    for p in chain:
        parts.append(f'<a href="{p}.html">{html.escape(title_of(p))}</a>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">›</span> '.join(parts) + '</nav>'

def card(slug, extra_class="", show_date=False):
    p = posts[slug]
    meta = f'<span class="card-date">{nice_date(p["date"])}</span>' if show_date else ""
    sub = f'<p>{html.escape(p["subtitle"])}</p>' if p["subtitle"] else ""
    return (f'<a class="card {extra_class}" href="{slug}.html"><h3>{html.escape(p["title"])}</h3>{sub}{meta}</a>')

def portal_card(slug):
    p = posts[slug]; meta = PORTALS[slug]
    title = p["title"]
    return (f'<a class="portal" href="{slug}.html" style="--c:{meta["color"]}">'
            f'<span class="mono" aria-hidden="true">{meta["mono"]}</span>'
            f'<span class="portal-text"><strong>{html.escape(title)}</strong>'
            f'<span>{html.escape(p["subtitle"])}</span></span></a>')

def series_nav(slug):
    """prev / next for the pillars, youcubed tasks and SAT skills"""
    for seq, parent_label in ((PILLARS, "The Math Schools Skip"), (TASKS, "the youcubed Portal"), (URBAN_PARTS, "the Tim Urban Portal"),
                              ([s for _, sk in SAT_SKILLS for s in sk], "the SAT Math Skill Map")):
        if slug in seq:
            i = seq.index(slug)
            prev = seq[i - 1] if i > 0 else None
            nxt = seq[i + 1] if i < len(seq) - 1 else None
            parent = place[slug][1]
            out = '<nav class="series" aria-label="Series">'
            out += (f'<a class="prev" href="{prev}.html"><span>← Previous</span>{html.escape(posts[prev]["title"])}</a>' if prev else '<span></span>')
            out += f'<a class="up" href="{parent}.html">Back to {html.escape(parent_label)}</a>'
            out += (f'<a class="next" href="{nxt}.html"><span>Next →</span>{html.escape(posts[nxt]["title"])}</a>' if nxt else '<span></span>')
            return out + '</nav>'
    return ""

def section_footer(slug):
    sec, parent = place.get(slug, (None, None))
    if series_nav(slug):
        return series_nav(slug)
    target = parent or sec
    if not target or target == slug:
        return ""
    return f'<p class="backlink"><a href="{target}.html">← Back to {html.escape(title_of(target))}</a></p>'

# ---------------------------------------------------------------- build
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
shutil.copy(HERE / "style.css", OUT / "style.css")
if (EXPORT / "assets").exists():
    shutil.copytree(EXPORT / "assets", OUT / "assets", ignore=shutil.ignore_patterns("manifest.json"))
(OUT / ".nojekyll").write_text("")
(OUT / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d3a5f"/>'
    '<text x="32" y="46" font-size="40" text-anchor="middle" fill="#f2b33d" font-family="Georgia,serif">∑</text></svg>')

def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")

# extra content appended to some existing pages
APPEND = {
    "test-readiness": lambda: (
        '<h2>Portals</h2><div class="portal-grid">' + "".join(portal_card(s) for s in TR_PORTALS) + '</div>'
        '<h2>Go straight to practice</h2><div class="cards">' +
        "".join(card(s) for s in ["sat-math", "ged-math-khan-academy-practice-guide", "sat", "ged-math"]) + '</div>'),
}

for slug, p in posts.items():
    body_html = clean(p["file"].read_text(encoding="utf-8"))
    sec = place[slug][0]
    active = "start-here" if slug == "start-here" else sec
    date = "" if p["type"] == "page" or slug in SECTIONS or slug in PORTALS or slug == "start-here" else \
        f'<p class="dateline">{nice_date(p["date"])}</p>'
    sub = f'<p class="dek">{html.escape(p["subtitle"])}</p>' if p["subtitle"] else ""
    extra = APPEND[slug]() if slug in APPEND else ""
    portal_badge = ""
    if slug in PORTALS:
        m = PORTALS[slug]
        portal_badge = f'<span class="portal-badge" style="--c:{m["color"]}">Portal</span>'
    body = f"""
<article class="wrap narrow post">
  {crumbs(slug) if slug != "start-here" else ""}
  <header class="post-head">
    {portal_badge}
    <h1>{html.escape(p["title"])}</h1>
    {sub}
    {date}
  </header>
  <div class="prose">
{body_html}
{extra}
  </div>
  {section_footer(slug)}
</article>"""
    write(f"{slug}.html", page(p["title"], body, active, p["subtitle"] or TAGLINE))

# ---- section index pages
def section_page(key, intro, groups):
    inner = "".join(f'<h2>{h}</h2>{c}' for h, c in groups)
    body = f"""
<div class="wrap">
  <header class="section-head">
    {'<nav class="crumbs"><a href="index.html">Home</a></nav>'}
    <h1>{SECTIONS[key]}</h1>
    <p class="dek">{intro}</p>
  </header>
  {inner}
</div>"""
    write(f"{key}.html", page(SECTIONS[key], body, key, intro))

section_page("thinking-with-numbers",
    "Interesting problems, surprising results, and the numbers that come up in public life. Try each problem before you read the answer.",
    [("Portals", '<div class="portal-grid">' + "".join(portal_card(s) for s in TWN_PORTALS) + '</div>'),
     ("Problems and insights", '<div class="cards">' + "".join(card(s, show_date=True) for s in TWN_POSTS) + '</div>'),
     ("The Math Schools Skip: eight pillars", '<div class="cards compact">' + "".join(card(s) for s in PILLARS) + '</div>'),
     ("youcubed: eight tasks", '<div class="cards compact">' + "".join(card(s) for s in TASKS) + '</div>')])
section_page("thinking-with-ai",
    "Learning as a dialogue: what AI does to how we think, and practical tools for using it as a thinking partner instead of an answer machine.",
    [("Posts", '<div class="cards">' + "".join(card(s, show_date=True) for s in AI_POSTS) + '</div>')])
_habit_groups = []
if HABIT_PORTALS:
    _habit_groups.append(("Portals", '<div class="portal-grid">' + "".join(portal_card(s) for s in HABIT_PORTALS) + '</div>'))
_habit_groups.append(("Posts", '<div class="cards">' + "".join(card(s, show_date=True) for s in HABIT_POSTS) + '</div>'))
if URBAN_PARTS:
    _habit_groups.append(("What's Our Problem? in twelve parts", '<div class="cards compact">' + "".join(card(s) for s in URBAN_PARTS) + '</div>'))
section_page("thinking-habits",
    "How we decide what is true, and the habits of mind that keep us open to finding out we were wrong.",
    _habit_groups)

# ---- archive
def archive_list(slugs):
    rows = sorted(slugs, key=lambda s: posts[s]["date"], reverse=True)
    return "<ul class='archive'>" + "".join(
        f'<li><a href="{s}.html">{html.escape(posts[s]["title"])}</a><span class="muted"> · {nice_date(posts[s]["date"])}</span></li>'
        for s in rows) + "</ul>"
groups = []
if UNPLACED:
    groups.append(("Recent posts", archive_list(UNPLACED)))
for key, label in SECTIONS.items():
    groups.append((label, archive_list([s for s in posts if place[s][0] == key])))
body = '<div class="wrap narrow"><header class="section-head"><nav class="crumbs"><a href="index.html">Home</a></nav><h1>All posts</h1><p class="dek">Everything on Math Thinking Coach, by section.</p></header>' + \
    "".join(f"<h2>{h}</h2>{c}" for h, c in groups) + "</div>"
write("archive.html", page("All posts", body, None))

# ---- about (draft: Keith should review / replace)
about = """
<article class="wrap narrow post">
  <nav class="crumbs"><a href="index.html">Home</a></nav>
  <header class="post-head"><h1>About</h1><p class="dek">Math as a way of thinking, not a list of procedures.</p></header>
  <div class="prose">
    <p>Math Thinking Coach is about enjoying math and using it: noticing patterns, asking why a method works, and paying attention to the moments when intuition and math disagree. It is not about memorizing procedures.</p>
    <h2>Why it matters</h2>
    <p>Numbers run through public life. A budget "cut" that is really slower growth. A poll whose margin of error is bigger than the lead. A graph whose axis starts at the wrong place. A risk that sounds alarming as a percentage and small as a count. A community that can reason about numbers together makes better decisions, and that kind of numeracy is something anyone can learn.</p>
    <h2>Who it's for</h2>
    <p>Everyone. You don't need to be a "math person." Curiosity, patience, and a willingness to be surprised matter far more.</p>
    <h2>What's here</h2>
    <ul>
      <li><a href="thinking-with-numbers.html"><strong>Thinking with Numbers</strong></a>: problems to try, surprising math, and numbers in public life. A good first stop is <a href="the-penny-that-beat-10000.html">The Penny That Beat $10,000</a>.</li>
      <li><a href="thinking-with-ai.html"><strong>Thinking with AI</strong></a> and <a href="thinking-habits.html"><strong>Thinking Habits</strong></a>: how we learn, and how we decide what is true.</li>
      <li><a href="test-readiness.html"><strong>Test Readiness</strong></a>: free, practical help for SAT, PSAT, and GED math.</li>
    </ul>
    <h2>Who writes it</h2>
    <p>I'm Keith Grove, a retired math teacher in Newport, Rhode Island, with 35 years in the classroom. Everything here is free. Questions and ideas are always welcome at <a href="mailto:""" + EMAIL + """">""" + EMAIL + """</a>.</p>
    <p class="muted small">Math Thinking Coach is not affiliated with College Board, GED Testing Service, Khan Academy, or any other resource linked here.</p>
  </div>
</article>"""
write("about.html", page("About", about, "about"))

# ---- home
latest = sorted([s for s in posts if posts[s]["type"] == "newsletter" and s not in PORTALS and s != "start-here"],
                key=lambda s: (posts[s]["date"], posts[s]["id"]), reverse=True)[:6]
home = f"""
<section class="hero">
  <div class="wrap hero-inner">
    <p class="eyebrow">Math Thinking Coach</p>
    <h1><span class="h1-big">Math is a way of thinking.</span> <span class="h1-mid">Everyone can learn it.</span></h1>
    <p class="lede">Interesting problems, unexpected insights, and the power of mathematical thinking.</p>
    <p class="hero-ctas"><a class="btn big" href="start-here.html">Start here</a> <a class="btn big ghost" href="test-readiness.html">Preparing for a test?</a></p>
  </div>
</section>

<div class="wrap">
  <section class="home-block">
    <div class="block-head"><h2>Start with a surprise</h2><a href="thinking-with-numbers.html">All of Thinking with Numbers →</a></div>
    <div class="cards feature">{''.join(card(s) for s in ["the-penny-that-beat-10000", "when-99-accurate-means-about-9-likely", "ten-math-problems-every-citizen-should"])}</div>
  </section>

  <section class="home-block">
    <div class="block-head"><h2>Portals</h2><p class="muted">Each portal is a guided way into one great resource or idea, with problems to try along the way.</p></div>
    <h3 class="group-label">Thinking with Numbers</h3>
    <div class="portal-grid">{''.join(portal_card(s) for s in TWN_PORTALS)}</div>
    {('<h3 class="group-label">Thinking Habits</h3><div class="portal-grid">' + ''.join(portal_card(s) for s in HABIT_PORTALS) + '</div>') if HABIT_PORTALS else ''}
    <h3 class="group-label">Test Readiness</h3>
    <div class="portal-grid">{''.join(portal_card(s) for s in TR_PORTALS)}</div>
  </section>

  <section class="home-block two-up">
    <a class="panel" href="thinking-with-ai.html"><h2>Thinking with AI</h2><p>Learning as a dialogue, and tools for using AI as a thinking partner, not an answer machine.</p><span class="more">Read →</span></a>
    <a class="panel" href="thinking-habits.html"><h2>Thinking Habits</h2><p>How sincere, intelligent people reach opposite conclusions from the same numbers, and what helps.</p><span class="more">Read →</span></a>
  </section>

  <section class="home-block">
    <div class="block-head"><h2>Latest</h2><a href="archive.html">All posts →</a></div>
    <div class="cards">{''.join(card(s, show_date=True) for s in latest)}</div>
  </section>
</div>
"""
write("index.html", page(SITE, home, None, TAGLINE, "home"))

if unmapped:
    print("UNMAPPED internal links:", *sorted(unmapped), sep="\n  ")
print(f"Built {len(list(OUT.glob('*.html')))} pages into {OUT}")

# ---- Horizon Map preview at /horizon/ (see horizon/README.md).
# Runs after the main site is built; if it fails, the main site still publishes.
_hz = HERE.parent / "horizon" / "build_horizon.py"
if _hz.exists():
    import subprocess
    subprocess.run([sys.executable, str(_hz), str(OUT)], check=False)
