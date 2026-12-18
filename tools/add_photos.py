"""Add camp photos to the gallery.

Usage:
  python tools/add_photos.py "C:/path/to/photos" --album "Camp Nov 2026" --year 2026
  python tools/add_photos.py "C:/path/photo.jpg" --album "Camp Nov 2026" --caption "Donors at the camp"

Each photo is resized to max 1600 px (full view) and 640 px (thumbnail), saved as WebP in
assets/img/gallery/, and listed in data/gallery.json. Then commit and push - GitHub Pages updates itself.
Needs:  pip install pillow
"""
import argparse
import json
import os
import re
import sys
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "gallery")
DATA = os.path.join(ROOT, "data", "gallery.json")
EXT = (".jpg", ".jpeg", ".png", ".webp", ".heic")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "photo"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="a photo or a folder of photos")
    ap.add_argument("--album", default="Camp photos")
    ap.add_argument("--caption", default="")
    ap.add_argument("--year", default="")
    a = ap.parse_args()

    files = [a.src] if os.path.isfile(a.src) else sorted(
        os.path.join(a.src, f) for f in os.listdir(a.src) if f.lower().endswith(EXT))
    if not files:
        sys.exit("No photos found")
    os.makedirs(OUT, exist_ok=True)
    data = json.load(open(DATA, encoding="utf8")) if os.path.exists(DATA) else {"items": []}
    have = {i["src"] for i in data["items"]}
    added = 0
    for f in files:
        base = f"{slug(a.album)}-{slug(os.path.splitext(os.path.basename(f))[0])}"
        full, thumb = f"assets/img/gallery/{base}.webp", f"assets/img/gallery/{base}-t.webp"
        if full in have:
            continue
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        big = im.copy(); big.thumbnail((1600, 1600)); big.save(os.path.join(ROOT, full), quality=82, method=6)
        sm = im.copy(); sm.thumbnail((640, 640)); sm.save(os.path.join(ROOT, thumb), quality=78, method=6)
        data["items"].append({"src": full, "thumb": thumb, "caption": a.caption, "album": a.album, "year": a.year})
        added += 1
    json.dump(data, open(DATA, "w", encoding="utf8"), indent=1, ensure_ascii=False)
    print(f"added {added} photo(s); gallery now has {len(data['items'])}")


main()
