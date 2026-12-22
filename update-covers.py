"""Run this after adding or removing images in the covers folder:

    py update-covers.py

It writes covers/covers.js, the list of cover images the website shows
when you open index.html on your own computer. (On GitHub Pages the site
also finds new images in /covers by itself.)
"""
from pathlib import Path

folder = Path(__file__).parent / "covers"
exts = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif"}
files = sorted(p.name for p in folder.iterdir() if p.suffix.lower() in exts)

lines = ",\n".join(f"  {name!r}" for name in files)
(folder / "covers.js").write_text(
    "// Made by update-covers.py - lists the images in this folder\n"
    f"window.COVER_FILES = [\n{lines}\n];\n",
    encoding="utf-8",
)
print(f"Found {len(files)} cover images, saved covers/covers.js")
