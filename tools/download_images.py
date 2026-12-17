# -*- coding: utf-8 -*-
"""
Copies every image from the old WordPress site into this repo, then rebuilds the pages.

    pip install pillow
    python tools/download_images.py

What it does for each image listed in tools/content.py:
  * downloads the original from the old site into  images/<same path>
  * shrinks anything larger than 2400 px on its long edge (phone and camera originals are huge)
  * converts opaque PNG screenshots to JPEG (several MB smaller, looks identical)
  * writes a 720 px preview into  thumbs/  for the gallery grids
  * records sizes so pages do not jump while loading, then runs build.py

It is safe to run again: files already downloaded are skipped. Use --force to redo everything.
Run it BEFORE the old site is taken down.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("This script needs Pillow. Install it with:  pip install pillow")

import build  # noqa: E402

BASE = os.environ.get("RK_BASE", "https://rkdesigngarage.com/wp-content/uploads/")
MAX_FULL = 2400
THUMB = 720
UA = {"User-Agent": "Mozilla/5.0 (RKDESIGNGARAGE site migration)"}


def fetch(path):
    """Return image bytes for an uploads path, trying the original first."""
    last = None
    for suffix in ("", "?w=2000", "?w=1024"):
        req = urllib.request.Request(BASE + quote(path, safe="/") + suffix, headers=UA)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read()
                if data:
                    return data
            except urllib.error.HTTPError as e:
                last = e
                if e.code in (403, 404):
                    break           # try the next suffix
                time.sleep(1 + attempt)
            except Exception as e:  # network hiccup
                last = e
                time.sleep(1 + attempt)
    raise RuntimeError(f"download failed: {last}")


def has_alpha(im):
    if im.mode in ("RGBA", "LA"):
        return im.getchannel("A").getextrema()[0] < 255
    return im.mode == "P" and "transparency" in im.info


def process(path, force):
    """Download + optimise one image. Returns (path, saved_full_rel, thumb_w, thumb_h)."""
    stem, ext = os.path.splitext(path)
    thumb_rel = "thumbs/" + stem + ".jpg"
    thumb_abs = ROOT / thumb_rel

    # work out where the full-size copy lives (PNG may become JPG)
    candidates = [path, stem + ".jpg"] if ext.lower() == ".png" else [path]
    existing = next((c for c in candidates if (ROOT / "images" / c).exists()), None)

    if existing and thumb_abs.exists() and not force:
        with Image.open(thumb_abs) as t:
            return path, existing, t.width, t.height

    if existing and not force:
        im = Image.open(ROOT / "images" / existing)
        im.load()
        saved = existing
    else:
        raw = fetch(path)
        tmp = ROOT / "images" / (path + ".part")
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_bytes(raw)
        try:
            im = Image.open(tmp)
            im.load()
        except Exception as e:
            tmp.unlink(missing_ok=True)
            raise RuntimeError(f"not a valid image ({e})")
        tmp.unlink(missing_ok=True)

        im = ImageOps.exif_transpose(im)
        if max(im.size) > MAX_FULL:
            im.thumbnail((MAX_FULL, MAX_FULL), Image.LANCZOS)

        out = ROOT / "images" / path
        out.parent.mkdir(parents=True, exist_ok=True)
        if ext.lower() == ".png" and not has_alpha(im):
            saved = stem + ".jpg"
            out = ROOT / "images" / saved
            im.convert("RGB").save(out, "JPEG", quality=90, optimize=True, progressive=True)
        elif ext.lower() in (".jpg", ".jpeg"):
            saved = path
            im.convert("RGB").save(out, "JPEG", quality=90, optimize=True, progressive=True)
        else:
            saved = path
            im.save(out, optimize=True)

    th = im.copy()
    th.thumbnail((THUMB, THUMB), Image.LANCZOS)
    thumb_abs.parent.mkdir(parents=True, exist_ok=True)
    flat = th
    if th.mode in ("RGBA", "LA", "P"):
        flat = Image.new("RGB", th.size, (255, 255, 255))
        rgba = th.convert("RGBA")
        flat.paste(rgba, mask=rgba.getchannel("A"))
    else:
        flat = th.convert("RGB")
    flat.save(thumb_abs, "JPEG", quality=82, optimize=True, progressive=True)
    return path, saved, flat.width, flat.height


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="re-download and re-process everything")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    build.main()  # (re)writes tools/images.txt
    paths = [p.strip() for p in (HERE / "images.txt").read_text().splitlines() if p.strip()]
    print(f"{len(paths)} images to copy into images/ and thumbs/")

    dims, fullmap, failed = {}, {}, []
    done = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(process, p, args.force): p for p in paths}
        for f in as_completed(futs):
            p = futs[f]
            done += 1
            try:
                path, saved, w, h = f.result()
                dims[path] = [w, h]
                if saved != path:
                    fullmap[path] = saved
                print(f"[{done:3}/{len(paths)}] ok    {path}")
            except Exception as e:
                failed.append((p, str(e)))
                print(f"[{done:3}/{len(paths)}] FAIL  {p}  ({e})")

    (HERE / "dimensions.json").write_text(json.dumps(dims, indent=0, sort_keys=True))
    (HERE / "fullmap.json").write_text(json.dumps(fullmap, indent=0, sort_keys=True))
    fail_file = HERE / "failed.txt"
    if failed:
        fail_file.write_text("\n".join(f"{p}\t{e}" for p, e in failed) + "\n")
    elif fail_file.exists():
        fail_file.unlink()

    # rebuild so pages pick up sizes and any PNG->JPG renames
    import importlib
    importlib.reload(build)
    build.main()

    total = sum(f.stat().st_size for f in (ROOT / "images").rglob("*") if f.is_file())
    print(f"\nDone. {len(dims)} images ready, {len(failed)} failed. images/ is {total / 1e6:.0f} MB.")
    if failed:
        print("Failed images are listed in tools/failed.txt. Re-run the script to retry them.")


if __name__ == "__main__":
    main()
