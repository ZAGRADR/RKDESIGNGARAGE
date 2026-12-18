# -*- coding: utf-8 -*-
"""
Static site builder for RK Design Garage.  No dependencies, Python 3.8+.

    python tools/build.py

Reads tools/content.py and writes the .html pages into the repo root.
If tools/dimensions.json exists (created by download_images.py) the images get
width/height attributes so the page does not jump while photos load.
"""
import datetime
import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402

esc = html.escape

NAV = [
    ("index.html", "Home"),
    ("gallery.html", "Gallery"),
    ("woodworking.html", "Woodworking"),
    ("yard.html", "Yard"),
    ("workshop.html", "Workshop"),
    ("3d-design.html", "3D design"),
    ("other.html", "More projects"),
    ("news.html", "Shop news"),
]

def _load(name):
    try:
        return json.loads((HERE / name).read_text())
    except Exception:
        return {}


DIMS = _load("dimensions.json")      # thumbnail sizes, written by download_images.py
FULLMAP = _load("fullmap.json")      # original path -> saved path (opaque PNGs become JPGs)


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def asset_url(rel):
    """Link to a CSS/JS file with a version number taken from its contents (first 8 characters of its
    MD5 hash). The number changes whenever the file changes, so browsers fetch the new copy at once
    instead of reusing a saved old one."""
    return f"{rel}?v={hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]}"


def thumb_path(p):
    # thumbnails keep the original file extension, so the PowerShell and Python
    # downloaders both produce files that match the names the pages use
    return "thumbs/" + FULLMAP.get(p, p)


def full_path(p):
    return "images/" + FULLMAP.get(p, p)


def url(p):
    """URL-quote a repo-relative path (keeps slashes)."""
    return quote(p, safe="/")


STATUS_WORDS = {"sold": "sold", "available": "available", "gifted": "gifted",
                "donated": "donated", "traded": "traded"}
ART_RE = re.compile(r"\b(watercolor|ink|pastels|linocut|monotype|encaustic|photograph|print|sumi)\b", re.I)


def split_top(cap):
    """Split on commas that are not inside curly quotes or parentheses."""
    parts, buf, depth = [], [], 0
    for ch in cap:
        if ch in "“(":
            depth += 1
        elif ch in "”)":
            depth = max(0, depth - 1)
        if ch == "," and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf).strip())
    return [p for p in parts if p]


def parse_caption(cap):
    out = {"title": "", "detail": "", "status": None, "raw": cap or ""}
    if not cap:
        return out
    toks = [t.rstrip(". ").strip() for t in split_top(cap)]
    rest, status = [], None
    for t in toks[1:]:
        low = t.lower()
        if low in STATUS_WORDS:
            status = STATUS_WORDS[low]
        elif low.startswith("purchased by"):
            status = "sold"
            rest.append(t)
        elif low.startswith("donated to"):
            status = "donated"
            rest.append(t)
        else:
            rest.append(t)
    first = toks[0]
    if first.startswith("“") and first.endswith("”"):
        first = first[1:-1]
    out["title"] = first
    detail = ", ".join(rest)
    out["detail"] = detail[:1].upper() + detail[1:] if detail else ""
    out["status"] = status
    return out


def attrs_for_dims(p):
    d = DIMS.get(p)
    return f' width="{d[0]}" height="{d[1]}"' if d else ""


def mailto(subject):
    if not C.CONTACT_EMAIL:
        return ""
    return f"mailto:{C.CONTACT_EMAIL}?subject={quote(subject)}"


def lightbox_caption(info, year=None):
    bits = [info["title"]] if info["title"] else []
    if info["detail"]:
        bits.append(info["detail"])
    if year:
        bits.append(str(year))
    return " — ".join(bits) if len(bits) > 1 else (bits[0] if bits else "")


# ----------------------------------------------------------------------------
# page chrome
# ----------------------------------------------------------------------------
FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700'
    '&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">'
)

FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' rx='14' fill='%235b6986'/%3E"
    "%3Ctext x='32' y='43' font-family='Georgia,serif' font-size='30' font-weight='700' "
    "text-anchor='middle' fill='%23f6f7f9'%3ERK%3C/text%3E%3C/svg%3E"
)


def header(active):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        links.append(f'<li><a href="{href}"{cur}>{esc(label)}</a></li>')
    inquire = ""
    if C.CONTACT_EMAIL:
        inquire = f'<a class="btn small" href="{esc(mailto("Inquiry from the website"))}">Inquire</a>'
    return f"""
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="bar">
    <a class="brand" href="index.html">{esc(C.SITE_NAME)}</a>
    <button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav id="site-nav" aria-label="Main">
      <ul>{''.join(links)}</ul>
    </nav>
    {inquire}
  </div>
</header>"""


def footer():
    year = datetime.date.today().year
    crest = ""
    if C.LOGO_CREST:
        crest = (f'<img class="crest" src="{url(full_path(C.LOGO_CREST))}" alt="Family crest carved in maple" '
                 f'loading="lazy" width="96" height="96">')
    contact = ""
    if C.CONTACT_EMAIL:
        contact = f'<p><a href="mailto:{esc(C.CONTACT_EMAIL)}">{esc(C.CONTACT_EMAIL)}</a></p>'
    links = "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h, l in NAV)
    return f"""
<footer class="site-footer">
  <div class="wrap foot">
    {crest}
    <div>
      <p class="foot-name">{esc(C.SITE_NAME)}</p>
      {contact}
      <p class="small-note">All artwork and projects © {year} RK Design Garage.</p>
    </div>
    <ul class="foot-links">{links}</ul>
  </div>
</footer>

<dialog id="lb" aria-label="Image viewer">
  <button class="lb-btn lb-close" aria-label="Close">×</button>
  <button class="lb-btn lb-prev" aria-label="Previous image">‹</button>
  <figure>
    <img alt="">
    <figcaption></figcaption>
  </figure>
  <button class="lb-btn lb-next" aria-label="Next image">›</button>
</dialog>
<script src="{asset_url('assets/js/site.js')}" defer></script>"""


def page(slug, title, body, active, description=None, og_image=None):
    full_title = f"{title} | {C.SITE_NAME}" if slug != "index.html" else f"{C.SITE_NAME}: {C.SITE_TAGLINE}"
    desc = description or C.SITE_DESCRIPTION
    og = ""
    if og_image:
        og = f'<meta property="og:image" content="{esc(C.SITE_URL + url(og_image))}">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{esc(C.SITE_URL + ('' if slug == 'index.html' else slug))}">
{og}
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{FAVICON}">
{FONTS}
<link rel="stylesheet" href="{asset_url('assets/css/style.css')}">
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
"""


# ----------------------------------------------------------------------------
# components
# ----------------------------------------------------------------------------
def img_tag(p, alt, eager=False, use_full=False):
    src = full_path(p) if use_full else thumb_path(p)
    dims = "" if use_full else attrs_for_dims(p)
    loading = "eager" if eager else "lazy"
    return f'<img src="{url(src)}" alt="{esc(alt)}" loading="{loading}" decoding="async"{dims}>'


def simple_figure(path, caption, fallback_alt):
    info = parse_caption(caption)
    alt = info["raw"] or fallback_alt
    cap_html = ""
    if caption:
        cap = info["title"]
        if info["detail"]:
            cap += f", {info['detail'][:1].lower() + info['detail'][1:]}"
        cap_html = f'<p class="cap">{esc(cap)}</p>'
    lb = lightbox_caption(info)
    return (
        f'<li><a class="shot" href="{url(full_path(path))}" data-lb data-caption="{esc(lb)}">'
        f'{img_tag(path, alt)}</a>{cap_html}</li>'
    )


def section_html(sec, page_title, carousel=False, card=False):
    paras = "".join(f"<p>{esc(t)}</p>" for t in sec["text"])
    figs, seen = [], set()
    for path, cap in sec["images"]:
        if path in seen:
            continue
        seen.add(path)
        figs.append(simple_figure(path, cap, f"{sec['title']} ({page_title})"))
    # carousel: one photo at a time; site.js adds the arrows, counter and thumbnails
    cls = "carousel" if carousel else "wall"
    wall = f'<ul class="{cls}">{"".join(figs)}</ul>' if figs else ""
    if card:
        # one-photo project shown as a card in a grid: photo first, then title and text
        return f"""
<section class="block card" id="{sec['id']}">
  <ul class="card-photo">{"".join(figs)}</ul>
  <h2>{esc(sec['title'])}</h2>
  <div class="prose">{paras}</div>
</section>"""
    return f"""
<section class="block" id="{sec['id']}">
  <h2>{esc(sec['title'])}</h2>
  <div class="prose">{paras}</div>
  {wall}
</section>"""


def unique_images(sec):
    return len({path for path, _ in sec["images"]})


def section_page(slug, data, description, carousel=False, card_grid=False):
    """carousel: many-photo sections become carousels.
    card_grid: two or more one-photo sections in a row sit side by side as cards in a grid."""
    jump = "".join(f'<li><a href="#{s["id"]}">{esc(s["title"])}</a></li>' for s in data["sections"])
    intro = "".join(f"<p>{esc(t)}</p>" for t in data["intro"])
    parts, run = [], []

    def flush():
        if len(run) >= 2:
            cards = "".join(section_html(s, data["title"], carousel, card=True) for s in run)
            parts.append(f'\n<div class="card-grid">{cards}\n</div>')
        else:
            parts.extend(section_html(s, data["title"], carousel) for s in run)
        run.clear()

    for s in data["sections"]:
        if card_grid and unique_images(s) == 1:
            run.append(s)
            continue
        flush()
        parts.append(section_html(s, data["title"], carousel))
    flush()
    secs = "".join(parts)
    first = next((i[0] for s in data["sections"] for i in s["images"]), None)
    body = f"""
<div class="wrap">
  <div class="page-head">
    <h1>{esc(data['title'])}</h1>
    <div class="prose lead">{intro}</div>
    <nav class="jump" aria-label="On this page"><ul>{jump}</ul></nav>
  </div>
  {secs}
</div>"""
    return page(slug, data["title"], body, slug, description, thumb_path(first) if first else None)


# ----------------------------------------------------------------------------
# gallery
# ----------------------------------------------------------------------------
def gallery_items():
    """Flatten GALLERY to a list of dicts, newest year first."""
    items = []
    for year in sorted(C.GALLERY, reverse=True):
        last_type = "art"
        for path, cap in C.GALLERY[year]:
            info = parse_caption(cap)
            if cap:
                last_type = "art" if ART_RE.search(cap) else "made"
            items.append(dict(path=path, year=year, info=info, type=last_type))
    return items


def status_badge(info):
    s = info["status"]
    if not s:
        return ""
    cls = "avail" if s == "available" else "gone"
    return f'<span class="badge {cls}">{s.capitalize()}</span>'


def gallery_page():
    items = gallery_items()
    years = sorted(C.GALLERY, reverse=True)
    n_avail = sum(1 for i in items if i["info"]["status"] == "available")

    cards = []
    for it in items:
        info, year, p = it["info"], it["year"], it["path"]
        alt = info["raw"] or f"Work from {year}"
        lb = lightbox_caption(info, year)
        if info["status"]:
            lb += f" [{info['status'].capitalize()}]"
        detail = info["detail"]
        line2 = f"{detail}, {year}" if detail else str(year)
        title = f'<p class="t">{esc(info["title"])}</p>' if info["title"] else ""
        inquire = ""
        if info["status"] == "available" and C.CONTACT_EMAIL and info["title"]:
            subj = "Inquiry: %s (%s)" % (info["title"], year)
            inquire = ('<a class="inq" href="%s">Inquire about this piece</a>' % esc(mailto(subj)))
        cards.append(f"""
<li class="item" data-year="{year}" data-status="{info['status'] or ''}" data-type="{it['type']}">
  <a class="shot" href="{url(full_path(p))}" data-lb data-caption="{esc(lb)}">{img_tag(p, alt)}</a>
  <div class="meta">
    {title}
    <p class="d">{esc(line2)}</p>
    {status_badge(info)}
    {inquire}
  </div>
</li>""")

    year_btns = "".join(
        f'<button type="button" class="chip" data-year="{y}" aria-pressed="false">{y}</button>' for y in years
    )
    body = f"""
<div class="wrap">
  <div class="page-head">
    <h1>Gallery</h1>
    <div class="prose lead"><p>{esc(C.GALLERY_INTRO)}</p></div>
  </div>

  <div class="filters" role="group" aria-label="Filter the gallery">
    <div class="chips" role="group" aria-label="Year">
      <button type="button" class="chip" data-year="all" aria-pressed="true">All years</button>
      {year_btns}
    </div>
    <div class="chips" role="group" aria-label="Kind of work">
      <button type="button" class="chip" data-type="all" aria-pressed="true">Everything</button>
      <button type="button" class="chip" data-type="art" aria-pressed="false">Paintings and prints</button>
      <button type="button" class="chip" data-type="made" aria-pressed="false">Built and made</button>
    </div>
    <label class="check"><input type="checkbox" id="only-avail"> Available only ({n_avail})</label>
  </div>
  <p id="count" class="count" aria-live="polite"></p>

  <ul class="wall gallery" id="gallery">{''.join(cards)}</ul>
  <p id="empty" class="empty" hidden>Nothing matches those filters. Try a different year or switch off “Available only”.</p>
</div>"""
    first = items[0]["path"] if items else None
    return page("gallery.html", "Gallery", body, "gallery.html",
                "Watercolors, ink, prints and encaustic paintings by year, with current availability.",
                thumb_path(first) if first else None)


# ----------------------------------------------------------------------------
# home
# ----------------------------------------------------------------------------
def home_page():
    # hero collage
    h = C.HERO_IMAGES
    hero_tiles = []
    for i, p in enumerate(h):
        use_full = i == 0
        hero_tiles.append(f'<li class="t{i + 1}">{img_tag(p, "", eager=i == 0, use_full=use_full)}</li>')

    # featured art and projects: recent titled artworks (open in the lightbox)
    # mixed with HOME_FEATURED (art and projects that link to their page)
    art = [it for it in gallery_items() if it["info"]["status"] == "available" and it["type"] == "art" and it["info"]["title"]]
    art_cards = []
    for it in art[:8]:
        info, year, p = it["info"], it["year"], it["path"]
        lb = lightbox_caption(info, year)
        line2 = f"{info['detail']}, {year}" if info["detail"] else str(year)
        art_cards.append(f"""
<li class="item">
  <a class="shot" href="{url(full_path(p))}" data-lb data-caption="{esc(lb)}">{img_tag(p, info['raw'])}</a>
  <div class="meta"><p class="t">{esc(info['title'])}</p><p class="d">{esc(line2)}</p></div>
</li>""")
    sel = []
    for path, title, detail, link in C.HOME_FEATURED:
        sel.append(f"""
<li class="item">
  <a class="shot" href="{link}">{img_tag(path, title)}</a>
  <div class="meta"><p class="t"><a href="{link}">{esc(title)}</a></p><p class="d">{esc(detail)}</p></div>
</li>""")
    featured = []
    for i in range(max(len(art_cards), len(sel))):   # alternate the two lists
        featured += art_cards[i:i + 1] + sel[i:i + 1]
    featured_html = f"""
<section class="block wrap" id="featured">
  <div class="block-head"><h2>Featured art and projects</h2></div>
  <ul class="wall">{''.join(featured)}</ul>
</section>"""

    intro = "".join(f"<p>{esc(t)}</p>" for t in C.HOME_INTRO)

    news_teaser = f"""
<section class="block wrap news-teaser">
  <h2>From the shop</h2>
  <div class="prose">
    <p>{esc(C.NEWS_INTRO[1])}</p>
    <p>Recent shows include {esc(C.NEWS_EVENTS[3][1])} (where one painting was purchased by the city),
    {esc(C.NEWS_EVENTS[1][1])}, and {esc(C.NEWS_EVENTS[2][1])}.</p>
    <p><a class="textlink" href="news.html">Read the shop news</a></p>
  </div>
</section>"""

    contact = ""
    if C.CONTACT_EMAIL:
        contact = f"""
<section class="contact" id="contact">
  <div class="wrap">
    <h2>Interested in a piece, or have a project in mind?</h2>
    <p>Originals, prints and commissions. Tell me what you have in mind and I will get back to you.</p>
    <a class="btn" href="{esc(mailto('Inquiry from the website'))}">Email {esc(C.CONTACT_EMAIL)}</a>
  </div>
</section>"""

    cta2 = ""
    if C.CONTACT_EMAIL:
        cta2 = f'<a class="btn ghost" href="#contact">Get in touch</a>'

    body = f"""
<section class="hero wrap">
  <div class="hero-text">
    <h1>{esc(C.SITE_NAME)}</h1>
    <p class="hero-sub">{esc(C.SITE_DESCRIPTION)}</p>
    <div class="actions">
      <a class="btn" href="gallery.html">Browse the gallery</a>
      {cta2}
    </div>
  </div>
  <ul class="hero-wall" aria-hidden="true">{''.join(hero_tiles)}</ul>
</section>

{featured_html}

<section class="block wrap about">
  <h2>About this site</h2>
  <div class="prose">{intro}</div>
</section>

{news_teaser}
{contact}"""
    return page("index.html", "Home", body, "index.html", C.SITE_DESCRIPTION, full_path(C.HERO_IMAGES[0]))


# ----------------------------------------------------------------------------
# news
# ----------------------------------------------------------------------------
def news_page():
    """Newest first, grouped by year. A clickable index of every post sits at the top; each post has
    its date in a side column and its photos in a carousel, so long posts don't make the page long."""
    events = "".join(f"""
<li class="event">
  <a class="shot" href="{url(full_path(path))}" data-lb data-caption="{esc(title)}">{img_tag(path, title)}</a>
  <h4>{esc(title)}</h4><p>{esc(text)}</p>
</li>""" for path, title, text in C.NEWS_EVENTS)
    # the "End of the year edition" (intro text plus the list of shows) is a post like the others
    posts = [{"id": "end-of-year-2023", "date": C.NEWS_DATE, "title": "End of the year edition",
              "text": C.NEWS_INTRO, "images": [], "extra": f'<ul class="events">{events}\n</ul>'}]
    posts += C.NEWS_POSTS

    def when(p):
        return datetime.datetime.strptime(p["date"], "%B %d, %Y").date()

    posts.sort(key=when, reverse=True)   # newest first; posts on the same day keep their order

    years, index = {}, []
    for p in posts:
        years.setdefault(when(p).year, []).append(p)
    parts = []
    for year in sorted(years, reverse=True):
        links = "".join(f'<li><a href="#{p["id"]}"><span>{when(p):%b} {when(p).day}</span> {esc(p["title"])}</a></li>'
                        for p in years[year])
        index.append(f'<div><h2><a href="#y{year}">{year}</a></h2><ul>{links}</ul></div>')
        arts = []
        for p in years[year]:
            paras = "".join(f"<p>{esc(t)}</p>" for t in p["text"])
            figs = "".join(simple_figure(i, c, p["title"]) for i, c in p["images"])
            cls = "carousel" if len(p["images"]) > 1 else "wall single"
            photos = f'<ul class="{cls}">{figs}</ul>' if figs else ""
            arts.append(f"""
<article class="post" id="{p['id']}">
  <p class="date"><time datetime="{when(p).isoformat()}">{esc(p['date'])}</time></p>
  <div class="post-body">
    <h3>{esc(p['title'])}</h3>
    {f'<div class="prose">{paras}</div>' if paras else ''}{p.get('extra', '')}
    {photos}
  </div>
</article>""")
        parts.append(f'\n<section class="news-year" id="y{year}">\n<h2 class="year">{year}</h2>{"".join(arts)}\n</section>')
    body = f"""
<div class="wrap">
  <div class="page-head">
    <h1>Shop news</h1>
    <div class="prose lead"><p>Art shows, new paintings and workshop updates, newest first.</p></div>
    <nav class="news-index" aria-label="All posts">{''.join(index)}</nav>
  </div>
  {''.join(parts)}
</div>"""
    return page("news.html", "Shop news", body, "news.html",
                "Art shows, new paintings and workshop updates.", full_path(C.NEWS_EVENTS[3][0]))


# ----------------------------------------------------------------------------
# misc files
# ----------------------------------------------------------------------------
def not_found():
    body = """
<div class="wrap">
  <div class="page-head">
    <h1>Page not found</h1>
    <div class="prose lead"><p>That page does not exist. Try the <a href="index.html">home page</a> or the
    <a href="gallery.html">gallery</a>.</p></div>
  </div>
</div>"""
    return page("404.html", "Page not found", body, "")


def write(name, text):
    (ROOT / name).write_text(text, encoding="utf-8")


def collect_paths():
    """Every image path the site refers to (for the downloader)."""
    paths = []

    def add(p):
        if p and p not in paths:
            paths.append(p)

    add(C.LOGO_CREST)
    for p in C.HERO_IMAGES:
        add(p)
    for it in C.HOME_FEATURED:
        add(it[0])
    for year in C.GALLERY:
        for p, _ in C.GALLERY[year]:
            add(p)
    for data in (C.WOODWORKING, C.YARD, C.WORKSHOP, C.DESIGN_3D, C.OTHER):
        for s in data["sections"]:
            for p, _ in s["images"]:
                add(p)
    for p, _, _ in C.NEWS_EVENTS:
        add(p)
    for post in C.NEWS_POSTS:
        for p, _ in post["images"]:
            add(p)
    return paths


def main():
    write("index.html", home_page())
    write("gallery.html", gallery_page())
    write("woodworking.html", section_page("woodworking.html", C.WOODWORKING,
          "Furniture, boxes, cutting boards and carvings handmade in a garage workshop.",
          carousel=True))
    write("yard.html", section_page("yard.html", C.YARD,
          "A brick oven, gazebo, greenhouse, playhouse and gardens built around the house.",
          carousel=True))
    write("workshop.html", section_page("workshop.html", C.WORKSHOP,
          "Shop-built tools and jigs: drum sander, cyclone dust separator, clamping system and more.",
          carousel=True, card_grid=True))
    write("3d-design.html", section_page("3d-design.html", C.DESIGN_3D,
          "CAD design and 3D printing projects.",
          carousel=True))
    write("other.html", section_page("other.html", C.OTHER,
          "Ship models, carvings, coin rings and a house addition."))
    write("news.html", news_page())
    write("404.html", not_found())

    pages = ["index.html", "gallery.html", "woodworking.html", "yard.html", "workshop.html",
             "3d-design.html", "other.html", "news.html"]
    today = datetime.date.today().isoformat()
    urls = "".join(
        f"<url><loc>{C.SITE_URL}{'' if p == 'index.html' else p}</loc><lastmod>{today}</lastmod></url>"
        for p in pages)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n'
          f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C.SITE_URL}sitemap.xml\n")

    paths = collect_paths()
    (HERE / "images.txt").write_text("\n".join(paths) + "\n", encoding="utf-8")
    print(f"Built {len(pages) + 1} pages, {len(paths)} unique images referenced.")


if __name__ == "__main__":
    main()
