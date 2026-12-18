# RK Design Garage

Portfolio site for GitHub Pages. Plain HTML, CSS and a little JavaScript: no framework, no build service.
All content from the old WordPress site (rkdesigngarage.com) has been moved here, with every
image stored in this repo rather than linked from the old site.

## Set it up (about 10 minutes)

**1. Copy the files into your repo.** Put everything from this folder into your clone of
`ZAGRADR/RKDESIGNGARAGE`.

**2. Copy the images from the old site into the repo.** The pages are already written, but the
photos have to be fetched from the old site by a script that runs on your computer. On Windows,
open a terminal in the project folder and run (nothing needs installing):

```
powershell -ExecutionPolicy Bypass -File tools\download_images.ps1
```

This downloads all 475 images into `images/` (large copies) and `thumbs/` (small previews for the
gallery grids). It can be re-run safely; finished files are skipped. Anything that fails is listed in
`tools/failed.txt`. **Do this before the old site goes away.**
(If you have Python, `python tools/download_images.py` does the same and also compresses the photos.)

**3. Add your email.** Open `tools/content.py`, set `CONTACT_EMAIL = "you@example.com"`, then run:

```bash
python tools/build.py
```

That switches on the "Inquire" button in the header, an "Inquire about this piece" link under every
available work, and a contact section on the home page. Until you set it, none of those appear.

**4. Preview locally.** Double-click `index.html`. (Or, with Python, run `python -m http.server 8000` and open http://localhost:8000.)

**5. Publish.**

```bash
git add .
git commit -m "New RK Design Garage site"
git push
```

Then in GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/ (root)`**.
The site is live at https://rkdesigngarage.com/ (the old address, https://zagradr.github.io/RKDESIGNGARAGE/,
forwards there).

### Custom domain

rkdesigngarage.com is set up: the `CNAME` file in the repo root holds the domain, its DNS points at GitHub
Pages, and `SITE_URL` in `tools/content.py` is `https://rkdesigngarage.com/`. If the domain ever changes,
update all three and run `python tools/build.py`.

## Making changes

Everything on the site is defined in **`tools/content.py`**. Edit it, then run `python tools/build.py`
to regenerate the pages. Don't edit the `.html` files by hand; they are overwritten on every build.

**Add a new painting:** copy the photo into `images/` (for example `images/2026/sunset.jpg`), then add
a line to the right year in `GALLERY` (add a new `GALLERY[2026] = _lines("""...""")` block for a new year):

```
2026/sunset.jpg|“Evening Light”, watercolor, available
```

The caption format is `“Title”, medium, status`. The status words `available`, `sold`, `gifted`,
`donated` and `traded` become the little badge beside the work. `available` pieces also show up in the
"Available now" strip on the home page and in the gallery's "Available only" filter. To get a preview
image for new photos, run `python tools/download_images.py`; it skips everything already done, and
for local files it only needs the image to exist at `images/<path>`. (Or save a ≤720 px copy to
`thumbs/2026/sunset.jpg` yourself.)

**Mark a piece sold:** change `available` to `sold` in its caption and rebuild.

## What's where

| Path | Purpose |
|---|---|
| `index.html`, `gallery.html`, `woodworking.html`, `yard.html`, `workshop.html`, `3d-design.html`, `other.html`, `news.html` | Generated pages |
| `tools/content.py` | All text, captions and image lists |
| `tools/build.py` | Generates the pages |
| `tools/download_images.py` | One-time copy of images from the old site |
| `assets/` | Stylesheet and script |
| `images/`, `thumbs/` | Full-size and preview photos |

## Not carried over from the old site

- Visitor comments and the WordPress "like", share and subscribe widgets.
- Older Shop News posts from before December 2021 (the blog's page 2 onward). Most repeat work already
  shown in the Gallery and Yard pages.
- The video on the Garden Wind Sculpture section (it is hosted by WordPress.com). Download the original
  video, put it in the repo, and I can add it to the page.
- Placeholder entries that had no content yet: "Carver duplicator", "Miter saw station", "Puzzle cubes",
  "Upside down tomatoes", and the empty 2024–2026 gallery years.

A few obvious spelling mistakes in descriptions were corrected (for example "splated", "leenseed",
"Jurrasic"). Artwork titles are kept exactly as written, including "Lake K…".
