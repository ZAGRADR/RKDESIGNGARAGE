# RK Design Garage: project handoff

Read this first. It summarizes the earlier chat session that built this site.

## Goal
Portfolio site on GitHub Pages (repo: https://github.com/ZAGRADR/RKDESIGNGARAGE) to display the owner's
artwork and attract interested buyers. It replaces the old WordPress site at https://rkdesigngarage.com/
with a more modern look. **All images must be stored in this repo. Never hotlink images from the old site.**
User is on Windows 11 (ARM64), PowerShell. **Python is not installed.**

## How the site works
- Plain static HTML/CSS/JS, no framework. Pages are GENERATED. Do not hand-edit the root `.html` files.
- `tools/content.py` holds all text, captions, image lists and settings (`CONTACT_EMAIL`, `SITE_URL`).
- `tools/build.py` renders the pages (Python 3). Needs Python to run; see "Open items".
- `tools/images.txt` lists every image path (relative to the old site's `wp-content/uploads/`), written by build.py.
- `tools/download_images.ps1` (no dependencies) copies each image into `images/<path>` (resized to 2000 px wide
  via the old site's `?w=` parameter) and `thumbs/<path>` (720 px). `tools/download_images.py` is the Python
  equivalent (uses Pillow).
- `assets/css/style.css`, `assets/js/site.js`: styles, mobile menu, lightbox (native `<dialog>`), gallery filters
  (year, kind, "available only"; state in URL hash such as `gallery.html#2019` or `#available`).
- Gallery captions follow `â€œTitleâ€, medium, status`. Status words `available`, `sold`, `gifted`, `donated`,
  `traded` become badges. `available` works feed "Available now" on the home page and the Inquire mailto links.

## Pages
index, gallery (by year 2016-2023), woodworking, yard, workshop (was "Tools"), 3d-design, other ("More projects"),
news (was "Shop News"), 404. Plus sitemap.xml, robots.txt, .nojekyll.

## Design decisions
Light "gallery wall" look, slate (#5b6986, from the old site's theme colour) and a pine green accent used for
"available". Fonts: Bricolage Grotesque (headings), Newsreader (text), from Google Fonts. Dark mode supported.
Masonry layout so each work keeps its own proportions. Mobile checked at 390 px: no horizontal overflow.

## State when this file was written
- Site code is complete and was tested in a headless browser with placeholder images (filters, lightbox, mobile all work).
- The user was running `tools\download_images.ps1` on their PC to fetch the real photos. **Result unknown.**
  Check `images/`, `thumbs/` and `tools/failed.txt`. Re-run the script to retry failures (it skips finished files).
- `CONTACT_EMAIL` is blank since 2026-12-17: the owner asked to remove the email "for now". No page shows an email
  address or mailto link (header Inquire button, footer address, gallery "Inquire about this piece", home contact
  section and "Get in touch" button are all off). Setting `CONTACT_EMAIL` and rebuilding brings them all back.
- Live since 2026-12-17 on GitHub Pages (deploy from branch main / root), at https://rkdesigngarage.com/ since the
  owner added the `CNAME` file and DNS records the same day. `SITE_URL` was switched to it; the github.io address forwards.
  The domain is registered through WordPress.com (renews 2027-02-24); the WordPress plan can be cancelled, keep the domain.
  All pages and all 474 images were checked on the live site. Git is installed (`C:\Program Files\Git\cmd\git.exe`);
  commits use the GitHub noreply address, never the owner's real email. Pushing = commit, then `git push`; Pages
  redeploys by itself in 1-2 minutes.

## Changes made since (2026-12-15), without Python
- Images: 474 of 475 downloaded. `2016/01/image28.jpeg` (3D cutting board build) is gone from the old site and its
  CDN, so it was removed from `content.py`, `images.txt` and `other.html`.
- Woodworking and Yard pages: each project's photos are a carousel (`<ul class="carousel">`, styled in `style.css`,
  controls built by `site.js`). `build.py` emits this via `section_page(..., carousel=True)`.
- Yard (2026-12-17): "Playhouse" and "Playhouse addition" merged into one "Playhouse" section (original build photos,
  then the addition's).
- Yard: "Flowers" renamed "Flowers from my garden" (anchor still `#flowers`).
- Workshop: many-photo sections are carousels; two or more one-photo sections in a row become side-by-side cards in a
  `.card-grid` (Band saw, Box joint jig). `build.py`: `section_page(..., carousel=True, card_grid=True)`.
- 3D design: every section is a carousel (`carousel=True`).
- Home page: "Available now" and "Selected work" were merged into one "Featured art and projects" section
  (`#featured`): 8 titled available artworks (open in the lightbox) alternating with the 17 `HOME_FEATURED` items
  (link to their pages). Removed: the hero's "See what is available" button, the "See all available work" link and
  the per-card "Inquire about this piece" links (the gallery page keeps its Inquire links and #available filter).
- Shop news (2026-12-17): newest first, grouped by year, with a clickable index of every post at the top. Each post has
  its date in a side column (sticky on wide screens) and its photos in a carousel. The "End of the year edition" is now a
  normal post dated `NEWS_DATE` (November 27, 2023, from the old site's post list) with the shows as compact cards.
  `build.py` `news_page()`; `news.html` was regenerated by hand to match.
- Cache busting (2026-12-17): every page links `assets/css/style.css?v=<hash>` and `assets/js/site.js?v=<hash>`, the
  first 8 hex characters of the file's MD5 (`build.py` `asset_url()`). **Whenever style.css or site.js changes, update
  the `?v=` in all 9 pages** (a rebuild does it; without Python, compute it with `Get-FileHash -Algorithm MD5`), or
  visitors' browsers may keep the old file for up to 10 minutes and pages look broken.
- `index.html`, `other.html`, `woodworking.html`, `yard.html`, `workshop.html` and `3d-design.html` were edited by hand to match; a rebuild with `build.py` gives the same result.

## Open items
1. Look at every page with real photos for odd crops or empty captions (no broken images remain).
2. Install Python (or have Claude Code do the page edits another way) so `python tools/build.py` can regenerate pages.
   Whenever `content.py` changes, pages must be rebuilt.
3. Done: pushed, GitHub Pages enabled, rkdesigngarage.com connected. Owner still needs to tick "Enforce HTTPS"
   (Settings > Pages) so http:// redirects to https://.
4. The old site is a WordPress.com blog; keep it online until the images are confirmed copied.

## Deliberately not migrated
Visitor comments and WordPress like/share/subscribe widgets; Shop News posts older than Dec 2021 (blog pages 2+);
the Garden Wind Sculpture video (hosted by WordPress.com; ask the owner for the original file);
empty placeholder entries (Carver duplicator, Miter saw station, Puzzle cubes, Upside down tomatoes, 2024-2026).
Spelling mistakes in descriptions were corrected. Artwork titles were kept as written (e.g. "Lake Kâ€¦").
Some gallery images have no caption because the old site had none; ask the owner if they want titles added.

## Ideas the owner may want next
Titles/prices on available works, an About page and artist statement, a custom domain, a proper contact form
(GitHub Pages is static, so this needs a service such as Formspree), photo order tweaks.
