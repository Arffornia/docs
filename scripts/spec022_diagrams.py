#!/usr/bin/env python3
"""Render the spec 022 top-view diagrams (docs/specs/022-spectacular-multiblocks/*.{light,dark}.svg).

    python3 scripts/spec022_diagrams.py
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "specs", "022-spectacular-multiblocks")

THEMES = {
    "light": dict(bg="#f7f5f2", grid="#e4ded6", ink="#2b2622", muted="#7a7068", beam="#7c3aed", glow="#c4b5fd",
                  pylon="#3f3a36", booster="#d97706", focus="#0891b2", detector="#fde7c7", detector_ink="#9a3412",
                  injector="#be123c", brick="#b4532a", casing="#6b7280", channel="#d97706", molten="#f59e0b",
                  crucible="#7c2d12", port_in="#2563eb", port_out="#16a34a", port_e="#dc2626"),
    "dark": dict(bg="#0e1418", grid="#1d262c", ink="#e8e2da", muted="#9aa3a8", beam="#a78bfa", glow="#4c1d95",
                 pylon="#cbd5e1", booster="#fbbf24", focus="#22d3ee", detector="#3b2414", detector_ink="#fdba74",
                 injector="#fb7185", brick="#c2622f", casing="#94a3b8", channel="#f59e0b", molten="#fbbf24",
                 crucible="#fdba74", port_in="#60a5fa", port_out="#4ade80", port_e="#f87171"),
}

FONT = 'font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif"'


def text(x, y, s, c, size=13, anchor="start", weight="400"):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" {FONT}>{s}</text>'


def hexagon(cx, cy, r, fill, stroke):
    pts = " ".join(f"{cx + r * math.cos(math.radians(60 * i + 30)):.1f},{cy + r * math.sin(math.radians(60 * i + 30)):.1f}" for i in range(6))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


# Ring of 10 placed pylons in block coordinates (x east, z south), the injector on the south side.
PYLONS = [(0, 40), (-22, 34), (-34, 16), (-30, -6), (-14, -20), (8, -22), (28, -12), (36, 6), (30, 26), (14, 38)]
ROLES = ["injector", "guide", "booster", "guide", "focus", "guide", "booster", "guide", "focus", "guide"]
DETECTORS = [(2, "Spectrometer", "stage 8"), (4, "Calorimeter", "stage 9"), (6, "Quantum trap", "stage 10"), (8, "Void analyser", "stage 11")]


def ring(theme):
    t = THEMES[theme]
    w, h, scale, ox, oy = 1140, 640, 7.0, 400, 300
    p = [(ox + x * scale, oy + z * scale) for x, z in PYLONS]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'aria-label="Top view of a Particle Accelerator: ten pylons placed by the player form a closed polygon around the injector; '
           f'four detectors straddle beam segments; boosters and focus pylons sit between guides.">',
           f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>']
    for gx in range(20, 720, 28):
        out.append(f'<line x1="{gx}" y1="20" x2="{gx}" y2="{h - 20}" stroke="{t["grid"]}" stroke-width="1"/>')
    for gy in range(20, h, 28):
        out.append(f'<line x1="20" y1="{gy}" x2="712" y2="{gy}" stroke="{t["grid"]}" stroke-width="1"/>')
    loop = p + [p[0]]
    path = " ".join(f"{x:.1f},{y:.1f}" for x, y in loop)
    out.append(f'<polyline points="{path}" fill="none" stroke="{t["glow"]}" stroke-width="14" stroke-linejoin="round" opacity="0.6"/>')
    out.append(f'<polyline points="{path}" fill="none" stroke="{t["beam"]}" stroke-width="4" stroke-linejoin="round"/>')
    for i, label, stage in DETECTORS:
        (x1, y1), (x2, y2) = p[i], p[(i + 1) % len(p)]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        out.append(f'<g transform="translate({mx:.1f},{my:.1f}) rotate({ang:.1f})">'
                   f'<rect x="-26" y="-20" width="52" height="40" rx="6" fill="{t["detector"]}" stroke="{t["detector_ink"]}" stroke-width="2"/>'
                   f'<rect x="-26" y="-3" width="52" height="6" fill="{t["beam"]}" opacity="0.5"/></g>')
        nx, ny = mx - ox, my - oy
        n = math.hypot(nx, ny)
        lx, ly = mx + nx / n * 54, my + ny / n * 46
        anchor = "start" if nx > 30 else ("end" if nx < -30 else "middle")
        out.append(text(lx, ly, label, t["detector_ink"], 13, anchor, "600"))
        out.append(text(lx, ly + 15, stage, t["muted"], 11, anchor))
    colours = {"guide": t["pylon"], "booster": t["booster"], "focus": t["focus"], "injector": t["injector"]}
    for (x, y), role in zip(p, ROLES):
        if role == "injector":
            out.append(f'<rect x="{x - 16:.1f}" y="{y - 16:.1f}" width="32" height="32" rx="4" fill="{t["injector"]}" stroke="{t["ink"]}" stroke-width="2"/>')
        else:
            out.append(hexagon(x, y, 10, colours[role], t["bg"]))
    ix, iy = p[0]
    out.append(text(ix, iy + 34, "Injector (controller)", t["injector"], 13, "middle", "600"))
    (ax, ay), (bx, by) = p[1], p[2]
    out.append(text((ax + bx) / 2 - 40, (ay + by) / 2 + 4, "4 to 24 blocks", t["muted"], 11, "end"))
    out.append(text(p[5][0] - 10, p[5][1] + 60, "bend at a pylon: 45° Mk1 · 60° Mk2 · 90° Mk3", t["muted"], 11, "middle"))
    lx = 750
    out.append(text(lx, 60, "Particle Accelerator, top view", t["ink"], 17, "start", "700"))
    out.append(text(lx, 82, "example: 10 pylons, ring length 240 blocks", t["muted"], 12))
    rows = [("injector", "Injector: forms the ring, takes the beam material and power"),
            ("guide", "Guide pylon: bends the beam"),
            ("booster", "Booster pylon: adds beam energy, draws FE"),
            ("focus", "Focus pylon: narrows the beam, needed from stage 9")]
    y = 120
    for role, label in rows:
        if role == "injector":
            out.append(f'<rect x="{lx}" y="{y - 10}" width="18" height="18" rx="3" fill="{t["injector"]}"/>')
        else:
            out.append(hexagon(lx + 9, y - 1, 9, colours[role], t["bg"]))
        out.append(text(lx + 30, y + 4, label, t["ink"], 12))
        y += 30
    out.append(f'<rect x="{lx}" y="{y - 12}" width="26" height="20" rx="4" fill="{t["detector"]}" stroke="{t["detector_ink"]}" stroke-width="2"/>')
    out.append(text(lx + 34, y + 3, "Detector: straddles a segment, makes one", t["ink"], 12))
    out.append(text(lx + 34, y + 19, "product family from the collisions", t["ink"], 12))
    y += 52
    out.append(f'<line x1="{lx}" y1="{y}" x2="{lx + 26}" y2="{y}" stroke="{t["beam"]}" stroke-width="4"/>')
    out.append(text(lx + 34, y + 4, "Beam segment, linked pylon to pylon with the Wrench", t["ink"], 12))
    y += 44
    for line in ["Rules", "· the ring closes back on the injector", "· longer ring + more boosters = higher energy",
                 "· a recipe asks for a minimum energy and", "  a detector type", "· 1 detector per 40 blocks of ring, 12 at most",
                 "· only the Injector and detector chunks", "  must be loaded while it runs",
                 "· grid: 4 blocks per square"]:
        out.append(text(lx, y, line, t["ink"] if line == "Rules" else t["muted"], 13 if line == "Rules" else 12,
                        "start", "700" if line == "Rules" else "400"))
        y += 20
    out.append("</svg>")
    return "\n".join(out)


KILNS = [((3, 6), "east"), ((9, 6), "west"), ((6, 9), "north"), ((6, 3), "south")]


def furnace(theme):
    t = THEMES[theme]
    cell, ox, oy = 34, 40, 40
    w, h = 13 * cell + 2 * ox + 330, 13 * cell + 2 * oy
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'aria-label="Top view of the Alloy Furnace test machine at its middle layer: a crucible in the centre, '
           f'four Smelter kilns west, east, south and north, each joined by a molten channel to the crucible.">',
           f'<rect width="{w}" height="{h}" rx="20" fill="{t["bg"]}"/>']

    def sq(x, z, fill, label=None, colour=None):
        out.append(f'<rect x="{ox + x * cell + 1}" y="{oy + z * cell + 1}" width="{cell - 2}" height="{cell - 2}" rx="4" fill="{fill}"/>')
        if label:
            out.append(text(ox + x * cell + cell / 2, oy + z * cell + cell / 2 + 5, label, colour or t["bg"], 13, "middle", "700"))

    for x in range(13):
        for z in range(13):
            out.append(f'<rect x="{ox + x * cell}" y="{oy + z * cell}" width="{cell}" height="{cell}" fill="none" stroke="{t["grid"]}"/>')
    steps = {"east": (1, 0), "west": (-1, 0), "north": (0, -1), "south": (0, 1)}
    for (cx, cz), front in KILNS:
        dx, dz = steps[front]
        for x in range(cx - 1, cx + 2):
            for z in range(cz - 1, cz + 2):
                sq(x, z, t["brick"])
        sq(cx, cz, t["molten"], "#", t["bg"])
        sq(cx + dx, cz + dz, t["casing"], "K")
        sq(cx - dx, cz - dz, t["port_e"], "E")
        sq(cx - dz, cz + dx, t["port_in"], "I")
        sq(cx + dz, cz - dx, t["port_out"], "O")
        sq(cx + 2 * dx, cz + 2 * dz, t["channel"], "~", t["bg"])
    sq(6, 6, t["crucible"], "H", t["bg"])
    out.append(f'<rect x="{ox + 5 * cell}" y="{oy + 8 * cell - 4}" width="{3 * cell}" height="{3 * cell + 8}" rx="8" fill="none" '
               f'stroke="{t["muted"]}" stroke-width="2" stroke-dasharray="6 5"/>')
    out.append(f'<rect x="{ox + 5 * cell}" y="{oy + 2 * cell - 4}" width="{3 * cell}" height="{3 * cell + 8}" rx="8" fill="none" '
               f'stroke="{t["muted"]}" stroke-width="2" stroke-dasharray="2 4"/>')
    lx = ox + 13 * cell + 30
    rows = [(t["crucible"], "H", "Alloy Crucible: the trigger, becomes the furnace"),
            (t["channel"], "~", "Molten Channel: runs level from H to a kiln front"),
            (t["casing"], "K", "Smelter controller: the kiln's front, faces a channel"),
            (t["port_in"], "I", "Item input port of a kiln"),
            (t["port_out"], "O", "Item output port of a kiln"),
            (t["port_e"], "E", "Energy port of a kiln"),
            (t["brick"], "", "Bricks (casing below, bricks on top)")]
    out.append(text(lx, 60, "Alloy Furnace, middle layer", t["ink"], 17, "start", "700"))
    y = 96
    for fill, label, desc in rows:
        out.append(f'<rect x="{lx}" y="{y - 14}" width="22" height="22" rx="4" fill="{fill}"/>')
        if label:
            out.append(text(lx + 11, y + 2, label, t["bg"], 12, "middle", "700"))
        out.append(text(lx + 32, y + 2, desc, t["ink"], 12))
        y += 32
    for line in ["West + east kilns: 2-kiln furnace, 2-metal alloys", "Dashed: 3rd kiln, unlocks 3-metal alloys",
                 "Dotted: 4th kiln, two 2-metal crafts at once", "Craft time never changes",
                 "Each kiln is an unformed Smelter", "Up to 16 channel blocks"]:
        out.append(text(lx, y + 10, line, t["muted"], 12))
        y += 22
    out.append("</svg>")
    return "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    for theme in THEMES:
        for name, render in (("ring-top", ring), ("alloy-furnace-top", furnace)):
            with open(os.path.join(OUT, f"{name}.{theme}.svg"), "w") as f:
                f.write(render(theme) + "\n")


if __name__ == "__main__":
    main()
