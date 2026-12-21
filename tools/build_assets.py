#!/usr/bin/env python3
"""Build the vector assets for the AI-HL-PR label.

Writes SVG icons, banner labels and README badges into ../assets/.
Text in the banners and badges is converted to outlines (Liberation Sans
Bold, SIL Open Font Licence), so the files render the same everywhere
without depending on installed fonts.

    python3 tools/build_assets.py
"""
import base64
import os
import sys
import urllib.parse

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "assets")
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PHRASE = "AI uses Human Labour and Planetary Resources"
SPEC = "https://github.com/AI-HL-PR/label"
INK = "#111111"

# Cube traced from AI-HL-PR-icon-black.png, normalised to a 100-unit width.
TOP, TL, TR, C = (50, 0), (0, 16.5), (100, 16.5), (50, 35.5)
BL, BR, B = (0, 82), (100, 82), (50, 103.4)
VIEW_W, VIEW_H = 100, 103.4


def pts(*p):
    return " ".join(f"{x:g},{y:g}" for x, y in p)


def cube(fill, line, ox=0.0, oy=0.0, scale=1.0, stroke=1.3):
    """Cube silhouette with the three edges meeting at the front corner."""
    g = f'<g transform="translate({ox:g} {oy:g}) scale({scale:g})">'
    g += f'<polygon points="{pts(TOP, TR, BR, B, BL, TL)}" fill="{fill}"/>'
    g += (f'<polyline points="{pts(TL, C, TR)}" fill="none" stroke="{line}" '
          f'stroke-width="{stroke}" stroke-linejoin="miter"/>')
    g += (f'<line x1="{C[0]}" y1="{C[1]}" x2="{B[0]}" y2="{B[1]}" '
          f'stroke="{line}" stroke-width="{stroke}"/>')
    return g + "</g>"


class Outliner:
    """Turns a string into one SVG path, using the font's own metrics."""

    def __init__(self, path):
        self.font = TTFont(path)
        self.gs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]
        self.kern = {}

    def width(self, text, size):
        w = sum(self.hmtx[self.cmap[ord(ch)]][0] for ch in text)
        return w * size / self.upm

    def path(self, text, size, x, baseline):
        pen = SVGPathPen(self.gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        s = size / self.upm
        cursor = 0
        for ch in text:
            name = self.cmap[ord(ch)]
            tpen = TransformPen(pen, (s, 0, 0, -s, x + cursor * s, baseline))
            self.gs[name].draw(tpen)
            cursor += self.hmtx[name][0]
        return pen.getCommands()


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" '
            f'width="{w:g}" height="{h:g}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{body}</svg>\n")


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", name)


def main():
    os.makedirs(OUT, exist_ok=True)
    bold = Outliner(FONT_BOLD)
    reg = Outliner(FONT_REG)

    # Icons ---------------------------------------------------------------
    pad = 6
    w, h = VIEW_W + 2 * pad, VIEW_H + 2 * pad
    write("icon-black.svg", svg(w, h, cube(INK, "#ffffff", pad, pad), PHRASE))
    sq = max(w, h) + 10
    body = (f'<rect width="{sq:g}" height="{sq:g}" fill="{INK}"/>'
            + cube("#ffffff", INK, (sq - VIEW_W) / 2, (sq - VIEW_H) / 2))
    write("icon-reversed.svg", svg(sq, sq, body, PHRASE))

    # Banners (variant B and C, as vectors) -------------------------------
    H = 120
    cs = (H - 16) / VIEW_H              # cube scale
    cw = VIEW_W * cs
    size = 44
    tw = bold.width(PHRASE, size)
    bar_x = cw + 28
    bar_w = tw + 64
    W = bar_x + bar_w
    text = bold.path(PHRASE, size, bar_x + 32, H / 2 + size * 0.36)

    body = (cube(INK, "#ffffff", 0, 8, cs, 1.3)
            + f'<rect x="{bar_x:g}" y="18" width="{bar_w:g}" height="{H-36}" fill="{INK}"/>'
            + f'<path d="{text}" fill="#ffffff"/>')
    write("label-banner.svg", svg(W, H, body, PHRASE))

    RW = 16 + cw + 28 + tw + 32
    body = (f'<rect width="{RW:g}" height="{H}" fill="{INK}"/>'
            + cube("#ffffff", INK, 16, 8, cs, 1.3)
            + f'<path d="{bold.path(PHRASE, size, 16 + cw + 28, H / 2 + size * 0.36)}" fill="#ffffff"/>')
    write("label-banner-reversed.svg", svg(RW, H, body, PHRASE))

    # Text-only line for print (variant A as vector)
    body = (cube(INK, "#ffffff", 0, 8, cs, 1.3)
            + f'<path d="{bold.path(PHRASE, size, cw + 28, H / 2 + size * 0.36)}" fill="{INK}"/>')
    write("label-text.svg", svg(cw + 28 + tw + 8, H, body, PHRASE))

    # README badges, shields.io proportions --------------------------------
    def badge(left, right, lbg, rbg, rfg, name):
        fs, hh = 11, 20
        icon_w = 14
        lw = icon_w + 6 + reg.width(left, fs) + 10
        rw = reg.width(right, fs) + 12
        ic = cube("#ffffff", lbg, 5, 3, 14 / VIEW_H, 9)
        cid = "c-" + name.split(".")[0]
        body = (f'<clipPath id="{cid}"><rect width="{lw+rw:g}" height="{hh}" rx="3"/></clipPath>'
                f'<g clip-path="url(#{cid})">'
                f'<rect width="{lw:g}" height="{hh}" fill="{lbg}"/>'
                f'<rect x="{lw:g}" width="{rw:g}" height="{hh}" fill="{rbg}"/></g>'
                + ic
                + f'<path d="{reg.path(left, fs, icon_w + 9, 14)}" fill="#ffffff"/>'
                + f'<path d="{reg.path(right, fs, lw + 6, 14)}" fill="{rfg}"/>')
        if rbg.lower() in ("#ffffff", "#fff"):
            body += (f'<rect x="0.5" y="0.5" width="{lw+rw-1:g}" height="{hh-1}" rx="2.5" '
                     f'fill="none" stroke="{lbg}"/>')
        write(name, svg(lw + rw, hh, body, PHRASE))

    badge("AI uses", "Human Labour & Planetary Resources", INK, "#555555", "#ffffff", "badge.svg")
    badge("AI uses", "Human Labour & Planetary Resources", INK, "#ffffff", INK, "badge-light.svg")
    badge("AI-HL-PR", "acknowledged", INK, "#555555", "#ffffff", "badge-short.svg")

    # shields.io URL with the cube as its logo ------------------------------
    logo = svg(VIEW_W + 4, VIEW_H + 4, cube("#ffffff", "#000000", 2, 2, 1, 5), "AI-HL-PR")
    b64 = base64.b64encode(logo.encode()).decode()
    def esc(s):
        return urllib.parse.quote(s.replace("-", "--").replace("_", "__"), safe="")
    url = (f"https://img.shields.io/badge/{esc('AI uses')}-"
           f"{esc('Human Labour & Planetary Resources')}-111111"
           f"?logo=data:image/svg%2bxml;base64,{b64}")
    write("shields-url.txt", url + "\n")

    # Generator: inline the SVGs so the page works offline and as one file --
    import json
    labels = {}
    for f in sorted(os.listdir(OUT)):
        if f.endswith(".svg"):
            with open(os.path.join(OUT, f), encoding="utf-8") as fh:
                labels[f[:-4]] = fh.read().strip()
    gen = os.path.join(HERE, "..", "generator")
    with open(os.path.join(gen, "template.html"), encoding="utf-8") as fh:
        page = fh.read()
    page = page.replace("/*__LABELS__*/", json.dumps(labels).replace("</", "<\\/"))
    with open(os.path.join(gen, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)
    print("wrote generator/index.html")

    # WordPress plugin bundles its own copies of the label files
    import shutil
    wp = os.path.join(HERE, "..", "wordpress", "ai-hl-pr-label", "assets")
    os.makedirs(wp, exist_ok=True)
    for f in ("label-banner.svg", "label-banner-reversed.svg", "label-text.svg",
              "badge.svg", "badge-light.svg", "icon-black.svg"):
        shutil.copy(os.path.join(OUT, f), os.path.join(wp, f))
    print("copied assets into wordpress plugin")


if __name__ == "__main__":
    sys.exit(main())
