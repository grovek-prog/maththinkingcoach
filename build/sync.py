#!/usr/bin/env python3
"""Pull new and edited posts from the Substack feed into content/, and download
images and files hosted on Substack into content/assets/.

Run from the repository root:  python3 build/sync.py
Safe to run repeatedly; it only changes files when something is new or different.
"""
import csv, hashlib, json, os, re, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from bs4 import BeautifulSoup

FEED = os.environ.get("FEED_URL", "https://maththinkingcoach.substack.com/feed")
ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
POSTS = CONTENT / "posts"
CSV = CONTENT / "posts.csv"
ASSETS = CONTENT / "assets"
MANIFEST = ASSETS / "manifest.json"
NS = {"content": "http://purl.org/rss/1.0/modules/content/"}
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
      "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,application/json;q=0.8,*/*;q=0.7",
      "Accept-Language": "en-US,en;q=0.9"}
PROBLEMS = []

def report(msg):
    """Show a problem on the GitHub Actions run page (visible without signing in)."""
    PROBLEMS.append(msg)
    print(f"::warning::{msg}")
FIELDS = ["post_id", "post_date", "is_published", "email_sent_at", "inbox_sent_at", "type",
          "audience", "title", "subtitle", "podcast_url"]

def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def text_of(html):
    return re.sub(r"\s+", " ", BeautifulSoup(html, "html.parser").get_text(" ", strip=True))

def load_rows():
    with open(CSV, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def save_rows(rows):
    with open(CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)

# ------------------------------------------------------------------ feed
def sync_feed():
    try:
        root = ET.fromstring(get(FEED))
    except Exception as e:
        report(f"Could not read the Substack feed: {e}")
        return 0
    rows = load_rows()
    by_slug = {r["post_id"].split(".", 1)[1]: r for r in rows}
    changed = 0
    for item in root.iter("item"):
        link = (item.findtext("link") or "").strip()
        m = re.search(r"/p/([^/?#]+)", link)
        body = item.findtext("content:encoded", namespaces=NS)
        if not m or not body:
            continue
        slug = m.group(1)
        title = (item.findtext("title") or "").strip()
        subtitle = (item.findtext("description") or "").strip()
        try:
            dt = parsedate_to_datetime(item.findtext("pubDate"))
        except Exception:
            dt = None
        if slug in by_slug:
            row = by_slug[slug]
            path = POSTS / f"{row['post_id']}.html"
            old = path.read_text(encoding="utf-8") if path.exists() else ""
            if text_of(old) != text_of(body):
                path.write_text(body, encoding="utf-8")
                print(f"Updated post: {title}")
                changed += 1
            if row["title"] != title or row["subtitle"] != subtitle:
                row["title"], row["subtitle"] = title, subtitle
                changed += 1
            row["is_published"] = "true"
        else:
            pid = f"{int(dt.timestamp()) if dt else int(time.time())}.{slug}"
            (POSTS / f"{pid}.html").write_text(body, encoding="utf-8")
            row = dict(post_id=pid, post_date=dt.isoformat() if dt else "", is_published="true",
                       type="newsletter", audience="everyone", title=title, subtitle=subtitle)
            rows.append(row); by_slug[slug] = row
            print(f"New post: {title}")
            changed += 1
    if changed:
        save_rows(rows)
    return changed

# ------------------------------------------------------------------ edits to older posts
API = FEED.rsplit("/feed", 1)[0] + "/api/v1"

def sync_all_posts():
    """The feed only carries the newest ~20 posts. Check every known post (and
    any published post missing from content/) through Substack's public API."""
    rows = load_rows()
    by_slug = {r["post_id"].split(".", 1)[1]: r for r in rows}
    changed = 0
    # find posts we don't have yet (e.g. older ones that never appeared in the feed)
    try:
        offset = 0
        while offset < 1000:
            batch = json.loads(get(f"{API}/archive?sort=new&offset={offset}&limit=50"))
            if not batch:
                break
            for it in batch:
                slug = it.get("slug")
                if slug and slug not in by_slug and it.get("type") in ("newsletter", "page"):
                    by_slug[slug] = None
            offset += len(batch)
            if len(batch) < 50:
                break
    except Exception as e:
        report(f"Could not list Substack posts: {e}")
    ok = fail = 0
    first_err = None
    for slug, row in list(by_slug.items()):
        try:
            post = json.loads(get(f"{API}/posts/{urllib.parse.quote(slug)}"))
            ok += 1
        except Exception as e:
            fail += 1
            first_err = first_err or f"{slug}: {e}"
            continue
        body = post.get("body_html") or ""
        if not body:
            continue
        title = (post.get("title") or "").strip()
        subtitle = (post.get("subtitle") or "").strip()
        if row is None:
            pid = f"{post.get('id') or int(time.time())}.{slug}"
            (POSTS / f"{pid}.html").write_text(body, encoding="utf-8")
            row = dict(post_id=pid, post_date=post.get("post_date", ""), is_published="true",
                       type=post.get("type", "newsletter"), audience="everyone", title=title, subtitle=subtitle)
            rows.append(row); by_slug[slug] = row
            print(f"Added post: {title}"); changed += 1
            continue
        path = POSTS / f"{row['post_id']}.html"
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if text_of(old) != text_of(body) or ("button" in body and body.count("href=") != old.count("href=")):
            path.write_text(body, encoding="utf-8")
            print(f"Updated post: {title}"); changed += 1
        if title and (row["title"] != title or row["subtitle"] != subtitle):
            row["title"], row["subtitle"] = title, subtitle; changed += 1
        if row.get("is_published") != "true":
            row["is_published"] = "true"; changed += 1
    if fail and not ok:
        report(f"Could not read any post from Substack ({fail} tried). First error: {first_err}")
    print(f"Checked {ok} posts on Substack ({fail} failed).")
    if changed:
        save_rows(rows)
    return changed

# ------------------------------------------------------------------ assets
def original_url(src):
    """substackcdn.com/image/fetch/.../https%3A%2F%2Fsubstack-post-media... -> the S3 original"""
    m = re.search(r"/(https?%3A%2F%2F[^/?#\s\"']+)", src)
    return urllib.parse.unquote(m.group(1)) if m else src

ASSET_RE = re.compile(
    r"""(?:src|href)="(https://(?:substack-post-media\.s3\.amazonaws\.com/public/images/[^"]+"""
    r"""|substackcdn\.com/image/fetch/[^"]+|maththinkingcoach\.substack\.com/api/v1/file/[^"]+))\"""")

def sync_assets():
    ASSETS.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    wanted = set()
    for f in POSTS.glob("*.html"):
        for url in ASSET_RE.findall(f.read_text(encoding="utf-8")):
            url = url.replace("&amp;", "&")
            wanted.add(original_url(url) if "substackcdn.com" in url else url)
    got = 0
    for url in sorted(wanted):
        if url in manifest and (ASSETS / manifest[url]).exists():
            continue
        ext = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".bin"
        if ext not in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".pdf"):
            ext = ".bin"
        name = hashlib.sha1(url.encode()).hexdigest()[:16] + ext
        try:
            data = get(url, timeout=60)
        except Exception as e:
            print(f"  could not download {url}: {e}")
            continue
        (ASSETS / name).write_bytes(data)
        manifest[url] = name
        got += 1
    MANIFEST.write_text(json.dumps(manifest, indent=1, sort_keys=True))
    print(f"Assets: {got} downloaded, {len(manifest)} total")
    return got

if __name__ == "__main__":
    n = sync_feed()
    n += sync_all_posts()
    a = sync_assets()
    print(f"Done: {n} post changes, {a} new files.")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write(f"Substack sync: {n} post changes, {a} new files.\n")
            for m in PROBLEMS:
                f.write(f"- Problem: {m}\n")
