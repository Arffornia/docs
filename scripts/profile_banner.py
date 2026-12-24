#!/usr/bin/env python3
"""Generate the Arffornia org profile banner (dark + light), an animated, self-contained SVG.

Text is converted to paths (Chakra Petch, OFL) so it renders identically everywhere;
animation is pure CSS and stops under prefers-reduced-motion. No scripts, no external refs:
the picture of the assembly line is inside the file.
"""
import base64, math, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import os
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "profile", "fonts")
W, H = 1280, 400
# line.<theme>.webp comes from Arffornia_Assets tools/scenes/assembly-line/build.sh banner: 10 s of the line, row by row
PROFILE = Path(__file__).resolve().parent.parent / "profile"
CELL_W, CELL_H, COLUMNS, ROWS, SECONDS = 620, 400, 10, 6, 10
STILL_COLUMN, STILL_ROW = 3, 4
FONTS = {"bold": TTFont(FONT_DIR + "/ChakraPetch-Bold.ttf"), "medium": TTFont(FONT_DIR + "/ChakraPetch-Medium.ttf")}

THEMES = {
    "dark": dict(bg1="#0b1115", bg2="#131c22", grid="#8fb4c8", grid_o=".07", ink="#e6ecef", muted="#8da0ab", t1="#ffb36b", t2="#e0703c"),
    "light": dict(bg1="#f5f7f8", bg2="#e7ecef", grid="#46606f", grid_o=".08", ink="#172026", muted="#5a6a74", t1="#c25a24", t2="#8f3b14"),
}


def text_path(txt, font, size, x, y, tracking=0.0):
    """Return an SVG path 'd' for txt with baseline at (x, y); also returns advance width."""
    f = FONTS[font]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; pen = SVGPathPen(gs); cx = 0.0
    for ch in txt:
        g = cmap.get(ord(ch))
        if g is None:
            cx += size * 0.3; continue
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x + cx, y)))
        cx += gs[g].width * s + tracking
    return pen.getCommands(), cx - tracking


def iso(x, y, z=0, ox=930, oy=246, k=26):
    """Isometric projection of grid units to canvas pixels."""
    return (ox + (x - y) * k * math.cos(math.radians(30)), oy + (x + y) * k * math.sin(math.radians(30)) - z * k)


def build(theme):
    c = THEMES[theme]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Arffornia: a modded Minecraft server built around Satisfactory-style progression">']
    out.append(f"""<style>
@keyframes col {{ to {{ transform: translateX(-{CELL_W * COLUMNS}px) }} }}
@keyframes row {{ to {{ transform: translateY(-{CELL_H * ROWS}px) }} }}
.col {{ animation: col calc({SECONDS}s / {ROWS}) steps({COLUMNS}) infinite }} .row {{ animation: row {SECONDS}s steps({ROWS}) infinite }}
@media (prefers-reduced-motion: reduce) {{ .col {{ animation: none; transform: translateX(-{CELL_W * STILL_COLUMN}px) }} .row {{ animation: none; transform: translateY(-{CELL_H * STILL_ROW}px) }} }}
</style>""")
    out.append(f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
<linearGradient id="title" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c['t1']}"/><stop offset="1" stop-color="{c['t2']}"/></linearGradient>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>""")
    out.append(f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="url(#bg)"/>')
    # isometric grid
    g = []
    for i in range(-14, 15):
        a, b = iso(i, -14), iso(i, 14); g.append(f"M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}")
        a, b = iso(-14, i), iso(14, i); g.append(f"M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}")
    out.append(f'<path d="{"".join(g)}" stroke="{c["grid"]}" stroke-opacity="{c["grid_o"]}" stroke-width="1" fill="none"/>')

    # ---- the assembly line (right side): one sheet of pictures, moved a cell at a time ----
    sheet = base64.b64encode((PROFILE / f"line.{theme}.webp").read_bytes()).decode()
    out.append(f'<svg x="{W - CELL_W - 14}" y="0" width="{CELL_W}" height="{CELL_H}" viewBox="0 0 {CELL_W} {CELL_H}"><g class="row"><g class="col">'
               f'<image width="{CELL_W * COLUMNS}" height="{CELL_H * ROWS}" href="data:image/webp;base64,{sheet}"/></g></g></svg>')

    # ---- text (left side) ----
    d, _ = text_path("MODDED MINECRAFT  ·  NEOFORGE 1.21.1", "medium", 16, 64, 128, tracking=2.4)
    out.append(f'<path d="{d}" fill="{c["t1"]}"/>')
    d, w = text_path("ARFFORNIA", "bold", 104, 58, 228, tracking=4)
    out.append(f'<path d="{d}" fill="url(#title)"/>')
    d, _ = text_path("Progression that keeps every mod worth playing.", "medium", 25, 64, 282)
    out.append(f'<path d="{d}" fill="{c["ink"]}"/>')
    d, _ = text_path("Server · launcher · website · mods · Kubernetes", "medium", 18, 64, 322, tracking=.6)
    out.append(f'<path d="{d}" fill="{c["muted"]}"/>')
    out.append("</g></svg>")
    return "\n".join(out)


if __name__ == "__main__":
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    for t in THEMES:
        with open(f"{outdir}/banner.{t}.svg", "w") as f:
            f.write(build(t))
    print("ok")
