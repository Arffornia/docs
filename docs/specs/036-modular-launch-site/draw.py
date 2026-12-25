#!/usr/bin/env python3
"""Draw the plans of spec 036: python3 -B draw.py <site.txt of the mod> <output dir> <en|fr>

"Today" is drawn cell by cell from the mod's baked site file. The pad of the proposal is the same file, without what
stands on the ground around it. Model axes: x to the right, z towards the front (down on the plans), one unit a block.
"""
import sys
from collections import defaultdict
from pathlib import Path

SITE, OUT, LANG = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
FR = LANG == "fr"
PAD = (-12, -14, 12, 12)
MODULES = {"quay": (6, 4), "back": (6, 4), "fuel": (6, 6), "power": (8, 7)}
INK, PAPER, GRASS, LINE = "#23262b", "#f3f0e8", "#dfe5d3", "#8a8f86"
COLOR = {"pad": "#e7772a", "quay": "#2f7fb8", "back": "#c9581a", "fuel": "#1e9488", "power": "#b98a12", "base": "#b9b3a6"}
NAME = {"quay": ("Quay", "Quai"), "back": ("Return quay", "Quai retour"), "fuel": ("Fuel tank", "Réservoir"), "power": ("Power unit", "Groupe électrique"), "pad": ("Launch pad", "Pas de tir")}


def t(en, fr):
    return fr if FR else en


def name(kind):
    return NAME[kind][FR]


def columns():
    """level -> (x, z) -> set of heights with something solid, or an empty set for paint on the ground."""
    levels = defaultdict(lambda: defaultdict(set))
    for row in SITE.read_text().splitlines():
        w = row.split()
        if w[0] == "cell":
            level, _, y, z, first, last, solid = map(int, w[1:])
            for x in range(first, last + 1):
                heights = levels[level][x, z]
                if solid:
                    heights.add(y)
    return levels


CELLS = columns()


def pad_cells():
    """The feet, trunk, deck and tower only: no ground tanks behind, no floodlights, quays or paving."""
    kept = {}
    for (x, z), heights in CELLS[0].items():
        inside = PAD[0] <= x < PAD[2] and PAD[1] <= z < PAD[3]
        tank = z <= -10 and not -4 <= x < 4
        high = {y for y in heights if not (tank and y < 13) and not (z >= 10 and x not in (-1, 0))}
        if inside and high:
            kept[x, z] = high
    return kept


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>'


def text(x, y, s, size=13, fill=INK, anchor="start", weight=400):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def save(file, w, h, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" font-family="system-ui, Segoe UI, Roboto, sans-serif">'
           f'<rect width="{w}" height="{h}" fill="{PAPER}"/>{"".join(body)}</svg>\n')
    (OUT / f"{file}.{LANG}.svg").write_text(svg)


def frame(ox, oy, k, view, title, sub):
    """A window on the ground, `view` in blocks, with a grid every 10 blocks. Returns the drawing and the mapping."""
    x0, z0, x1, z1 = view
    X, Z = (lambda x: ox + (x - x0) * k), (lambda z: oy + (z - z0) * k)
    out = [text(ox, oy - 27, title, 17, weight=700), text(ox, oy - 9, sub, 13, "#5b6057"), rect(ox, oy, (x1 - x0) * k, (z1 - z0) * k, GRASS, 'rx="4"')]
    out += [f'<path d="M{X(x):g} {oy}V{Z(z1):g}" stroke="#cdd5be" stroke-width="1"/>' for x in range(x0 + 10, x1, 10)]
    out += [f'<path d="M{ox} {Z(z):g}H{X(x1):g}" stroke="#cdd5be" stroke-width="1"/>' for z in range(z0 + 10, z1, 10)]
    bar = X(x0 + 2)
    out.append(f'<path d="M{bar:g} {Z(z1 - 2):g}h{10 * k:g}" stroke="{INK}" stroke-width="3"/>' + text(bar + 10 * k + 6, Z(z1 - 2) + 4, t("10 blocks", "10 blocs"), 12))
    return out, X, Z


def cells(X, Z, k, grid, shade):
    out = []
    for z in sorted({z for _, z in grid}):
        xs = sorted(x for x, q in grid if q == z)
        start = 0
        for i in range(1, len(xs) + 1):
            if i == len(xs) or xs[i] != xs[i - 1] + 1 or shade(grid[xs[i], z]) != shade(grid[xs[start], z]):
                out.append(rect(X(xs[start]), Z(z), (xs[i - 1] - xs[start] + 1) * k + 0.3, k + 0.3, shade(grid[xs[start], z])))
                start = i
    return out


def today():
    k, view, body = 6, (-42, -21, 42, 27), []
    subs = [t("34 x 38 blocks, placed in one go", "34 × 38 blocs, posé d'un coup"), t("48 x 38: the wheel comes by itself", "48 × 38 : la roue arrive toute seule"),
            t("62 x 41: tanks, two quays", "62 × 41 : cuves, deux quais"), t("80 x 41: power hall, big tank", "80 × 41 : centrale, grande cuve")]
    for level in range(4):
        ox, oy = 20 + (level % 2) * 530, 50 + (level // 2) * 358
        out, X, Z = frame(ox, oy, k, view, t(f"Stage {level + 1}", f"Étape {level + 1}"), subs[level])
        out += cells(X, Z, k, CELLS[level], lambda h: "#cbbfa9" if not h else "#a08d74" if max(h) < 5 else "#6f6a64" if max(h) < 25 else "#4b4a4a")
        xs, zs = [x for x, _ in CELLS[level]], [z for _, z in CELLS[level]]
        out.append(rect(X(min(xs)), Z(min(zs)), (max(xs) - min(xs) + 1) * k, (max(zs) - min(zs) + 1) * k, "none", f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"'))
        body += out
    save("today", 1064, 712, body, t("The site today at its four sizes", "Le site d'aujourd'hui, à ses quatre tailles"))


def pad(X, Z, k):
    x0, z0, x1, z1 = PAD
    out = [rect(X(x0), Z(z0), (x1 - x0) * k, (z1 - z0) * k, "#f6dcc6", f'stroke="{COLOR["pad"]}" stroke-width="2.5"')]
    out += cells(X, Z, k, pad_cells(), lambda h: "#7b746c" if min(h) < 5 else "#c0a78f")
    return out + [f'<circle cx="{X(0):g}" cy="{Z(0):g}" r="{2.9 * k:g}" fill="{COLOR["pad"]}"/>', rect(X(-1), Z(8.6), 2 * k, 1.8 * k, INK)]


def line(X, Z, kind, at):
    """The buried line, from the nearest point of the module to the nearest point of the pad."""
    x, z, w, d = at
    px, pz = min(max(x + w / 2, PAD[0]), PAD[2]), min(max(z + d / 2, PAD[1]), PAD[3])
    mx, mz = min(max(px, x), x + w), min(max(pz, z), z + d)
    return f'<path d="M{X(mx):g} {Z(mz):g}L{X(px):g} {Z(pz):g}" stroke="{COLOR[kind]}" stroke-width="2.5" stroke-dasharray="3 5" fill="none"/>'


def module(X, Z, k, kind, x, z, label="up"):
    w, d = MODULES[kind]
    cy = Z(z) - 6 if label == "up" else Z(z + d) + 15
    return [line(X, Z, kind, (x, z, w, d)), rect(X(x), Z(z), w * k, d * k, COLOR[kind], f'stroke="{INK}" stroke-width="1"'), text(X(x + w / 2), cy, name(kind), 13, anchor="middle", weight=600)]


BASE = [(20, -24, 16, 12, ("your base", "ta base")), (-49, -4, 10, 22, ("your workshop", "ton atelier"))]
PLACED = [
    [("quay", -10, 15, "down")],
    [("quay", -10, 15, "down"), ("quay", -34, -3, "up"), ("back", -34, 13, "down")],
    [("quay", -10, 15, "down"), ("quay", -34, -3, "up"), ("back", -34, 13, "down"), ("fuel", 31, 4, "down")],
    [("quay", -10, 15, "down"), ("quay", -34, -3, "up"), ("back", -34, 13, "down"), ("fuel", 31, 4, "down"), ("power", 23, -11, "down")]]


def tiers():
    k, view, body = 6, (-50, -27, 50, 27), []
    titles = [t("Stage 1: the pad and one quay", "Étape 1 : le pas de tir et un quai"), t("Stage 2: the return quay, if you want it", "Étape 2 : le quai retour, si tu veux"),
              t("Stage 3: the fuel tank", "Étape 3 : le réservoir"), t("Stage 4: the power unit", "Étape 4 : le groupe électrique")]
    subs = [t("Everything you must place. The pad never gets wider", "Tout ce qu'il faut poser. Le pas de tir ne s'élargit jamais"), t("The rocket gets longer, on the same ground", "La fusée s'allonge, sur la même place"),
            t("The rocket gets its two boosters", "La fusée gagne ses deux boosters"), t("The rocket gets its last segment", "La fusée gagne son dernier étage")]
    for i in range(4):
        out, X, Z = frame(20 + (i % 2) * 630, 50 + (i // 2) * 394, k, view, titles[i], subs[i])
        out.append(rect(X(41), Z(-27), 6 * k, 54 * k, "#a9cbdc") + text(X(44), Z(-23), t("river", "rivière"), 12, "#34627a", "middle"))
        for x, z, w, d, label in BASE:
            out += [rect(X(x), Z(z), w * k, d * k, COLOR["base"], 'rx="2"'), text(X(x + w / 2), Z(z + d / 2) + 4, label[FR], 12, "#4c483f", "middle")]
        out += pad(X, Z, k) + [text(X(0), Z(PAD[1]) - 7, name("pad") + t(", 24 x 26", ", 24 × 26"), 13, anchor="middle", weight=600)]
        for kind, x, z, label in PLACED[i]:
            out += module(X, Z, k, kind, x, z, label)
        body += out
    save("tiers", 1270, 790, body, t("The proposal at its four tiers", "La proposition, à ses quatre paliers"))


def reach():
    k, body = 5, []
    out, X, Z = frame(20, 50, k, (-54, -52, 54, 52), t("Where a module may stand", "Où poser un module"), t("Up to 48 blocks from the rocket, outside the pad", "Jusqu'à 48 blocs de la fusée, hors du pas de tir"))
    out.append(f'<circle cx="{X(0):g}" cy="{Z(0):g}" r="{48 * k}" fill="#cfe3cf" stroke="#4f7f55" stroke-width="2" stroke-dasharray="7 5"/>')
    grid = CELLS[3]
    xs, zs = [x for x, _ in grid], [z for _, z in grid]
    out.append(rect(X(min(xs)), Z(min(zs)), 80 * k, 41 * k, "none", f'stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"') + text(X(-39), Z(22) + 14, t("today at stage 4: 80 x 41", "aujourd'hui à l'étape 4 : 80 × 41"), 13))
    out += pad(X, Z, k) + [f'<path d="M{X(0):g} {Z(0):g}L{X(34):g} {Z(-34):g}" stroke="{INK}" stroke-width="1.5"/>', text(X(25), Z(-29), "48", 15, weight=700)]
    save("range", 580, 590, body + out, t("Range of the modules", "Portée des modules"))
    sizes = []
    x = 30
    for kind, h in (("pad", 0), ("quay", 4), ("back", 4), ("fuel", 13), ("power", 8)):
        w, d = (24, 26) if kind == "pad" else MODULES[kind]
        sizes += [rect(x, 330 - d * 10, w * 10, d * 10, "#f6dcc6" if kind == "pad" else COLOR[kind], f'stroke="{COLOR["pad"] if kind == "pad" else INK}" stroke-width="2"')]
        sizes += [f'<path d="M{x + 10 * i} {330 - d * 10}v{d * 10}" stroke="#00000022"/>' for i in range(1, w)] + [f'<path d="M{x} {330 - 10 * i}h{w * 10}" stroke="#00000022"/>' for i in range(1, d)]
        sizes += [text(x, 352, name(kind), 15, weight=700), text(x, 371, f"{w} × {d}" + (t(f", {h} high", f", {h} de haut") if h else t(", tower 64 to 96", ", tour 64 à 96")), 13, "#5b6057")]
        x += max(w * 10, 128) + 30
    save("sizes", x, 390, sizes, t("Footprint of each module, one square is one block", "Taille au sol de chaque module, un carreau vaut un bloc"))


# Isometric scenes. Boxes are (x, y, z, width, height, depth, colour); x right-down, z left-down, y up.
def shade(color, f):
    return "#" + "".join(f"{min(255, int(int(color[i:i + 2], 16) * f)):02x}" for i in (1, 3, 5))


def back_to_front(boxes):
    """Boxes that never overlap in space: one is drawn before all those in front of it, beside it or above it."""
    def behind(a, b):
        ahead = any(a[i] + a[i + 3] <= b[i] + 1e-6 for i in range(3))
        return ahead and not any(b[i] + b[i + 3] <= a[i] + 1e-6 for i in range(3))
    left, done = list(boxes), []
    while left:
        free = next((b for b in left if not any(behind(a, b) for a in left if a is not b)), left[0])
        left.remove(free)
        done.append(free)
    return done


def iso(ox, oy, k, boxes):
    P = lambda x, y, z: f"{ox + (x - z) * k * 0.866:.1f},{oy + (x + z) * k * 0.5 - y * k:.1f}"
    out = []
    for x, y, z, w, h, d, color, *alpha in back_to_front(boxes):
        a, b, c = x + w, y + h, z + d
        faces = [((x, b, z), (a, b, z), (a, b, c), (x, b, c), 1.08), ((x, y, c), (a, y, c), (a, b, c), (x, b, c), 0.86), ((a, y, z), (a, y, c), (a, b, c), (a, b, z), 0.66)]
        out += [f'<polygon points="{" ".join(P(*p) for p in q[:4])}" fill="{shade(color, q[4])}" {f"fill-opacity={chr(34)}{alpha[0]}{chr(34)}" if alpha else ""}/>' for q in faces]
    return out, P


STEEL, DARK, ORANGE, STONE = "#8d939a", "#4c5157", "#e7772a", "#b8b2a4"


def pad3d(tier=1, rocket=True, ghost=False, ready=False):
    c = (lambda q: "#58b368") if ghost else (lambda q: q)
    e = (0.45,) if ghost else ()
    out = [(-12, 0, -14, 24, 0.4, 26, c(STONE), *e)]
    for sx in (-1, 1):
        for sz in (-1, 1):
            out += [(sx * (9 - i * 1.3) - 1.5, i * 2.8, sz * (8 - i * 1.3) - 1.5, 3, 2.8, 3, c(STEEL if i % 2 else DARK), *e) for i in range(5)]
    out += [(-3, 0, -3, 6, 14, 6, c(DARK), *e), (-9, 14, -6, 18, 3, 12, c(ORANGE), *e), (-9, 17, -6, 18, 1.5, 12, c(DARK), *e)]
    top = 40 + tier * 5
    out += [(-3, y, -12, 6, 4, 5, c(STEEL if (y // 4) % 2 else DARK), *e) for y in range(0, top, 4)] + [(-1, top, -10, 2, 1.5, 17, c(ORANGE), *e)]
    if rocket:
        long = 14 + tier * 4
        out += [(-2, 20, -2, 4, 5, 4, c(DARK), *e), (-2, 25, -2, 4, long - 5, 4, c("#c9c3b6"), *e), (-2, 20 + long, -2, 4, 2, 4, c(ORANGE), *e), (-1.2, 22 + long, -1.2, 2.4, 3, 2.4, c(DARK), *e)]
        if tier >= 3:
            for s in (-6, 3):
                out += [(s, 20, -1.5, 3, 3, 3, c(DARK), *e), (s, 23, -1.5, 3, 14, 3, c("#c9c3b6"), *e), (s, 37, -1.5, 3, 2.5, 3, c(ORANGE), *e)]
    return out + [(-1, 0.4, 9, 2, 3, 1.6, "#ffb347" if ready else c(DARK), *e)]


def quay3d(x, z, piles=0, ghost=False):
    g = (0.55,) if ghost else ()
    c = (lambda q: "#58b368") if ghost else (lambda q: q)
    return [(x, 0, z, 6, 0.6, 4, c(COLOR["quay"]), *g), (x, 0.6, z, 6, 3.4, 1, c(DARK), *g)] + [(x + 0.6 + i * 1.8, 0.6, z + 1.8, 1.4, 1.4, 1.4, "#c98b4a") for i in range(piles)]


def tank3d(x, z):
    return [(x, 0, z, 6, 0.6, 6, STONE), (x + 0.8, 0.6, z + 0.8, 4.4, 10, 4.4, COLOR["fuel"]), (x + 1.4, 10.6, z + 1.4, 3.2, 1.6, 3.2, DARK)]


def man(x, z):
    return [(x, 0, z, 1.2, 1.4, 0.9, "#3a4a8c"), (x, 1.4, z, 1.2, 1.2, 0.9, "#2f8f8a"), (x + 0.15, 2.6, z, 0.9, 0.9, 0.9, "#d9a37e")]


def strip():
    W, H, body = 400, 430, []
    k = 3.6
    ground = lambda c="#a9bf8c": [(-24, -1, -20, 48, 1, 48, c)]
    ring = lambda out, P, at: out + [f'<path d="M{P(at[0], 0.1, at[1])} L{P(at[2], 0.1, at[3])}" stroke="{at[4]}" stroke-width="3" stroke-dasharray="4 5"/>']
    steps = [
        (ground() + pad3d(rocket=False, ghost=True) + man(6, 22), None, t("1. Place the pad", "1. Tu poses le pas de tir"), t("Green: it fits, at every size to come.", "Vert : ça tient, même plus tard."), t("Launch pad: 24 x 26. It never gets wider.", "Pas de tir : 24 × 26. Il ne s'élargira pas.")),
        (ground() + pad3d() + quay3d(-20, 18, ghost=True) + man(-12, 25), (-14, 18, -10, 12, COLOR["quay"]), t("2. Place the quay you were given", "2. Tu poses le quai offert"), t("Anywhere near. The line shows the link.", "Où tu veux, pas loin. Le trait montre le lien."), t("Quay linked. Goods go in here.", "Quai relié. Les objets entrent ici.")),
        (ground() + pad3d() + quay3d(-20, 18, 3) + man(-13, 23), None, t("3. Fill it", "3. Tu le remplis"), t("Right-click with the items, or run a belt.", "Clic droit avec les objets, ou un tapis."), t("Andesite alloy 32 / 32. Go to the launch post.", "Alliage d'andésite 32 / 32. Va au poste.")),
        (ground() + pad3d(ready=True) + quay3d(-20, 18) + man(2, 14), None, t("4. Launch", "4. Tu lances"), t("The post lights up: one button.", "Le poste s'allume : un seul bouton."), t("Everything is aboard. Launch!", "Tout est à bord. Lancer !")),
        (ground() + pad3d(2) + quay3d(-20, 18) + tank3d(17, 5) + [(14, 0, 16, 10, 0.3, 5, "#6fb0cf"), (19.5, 0, 11, 1, 1, 5, "#4c5157")] + man(9, 21), (17, 8, 12, 8, COLOR["fuel"]), t("5. At stage 3, a new module", "5. À l'étape 3, un nouveau module"), t("The fuel tank. Fill it with hydrogen.", "Le réservoir. Tu le remplis d'hydrogène."), t("The rocket waits: fuel 12 / 16 buckets.", "La fusée attend : carburant 12 / 16 seaux.")),
        (ground() + pad3d(3, ready=True) + quay3d(-20, 18) + tank3d(17, 5) + man(3, 16), None, t("6. The rocket gets its boosters", "6. La fusée gagne ses boosters"), t("Enough fuel: the button lights up.", "Assez de carburant : le bouton s'allume."), t("Fuel 16 / 16. Ready to launch.", "Carburant 16 / 16. Prête à partir."))]
    for i, (boxes, tie, title, what, says) in enumerate(steps):
        ox, oy = 20 + (i % 3) * (W + 20), 20 + (i // 3) * (H + 20)
        body.append(rect(ox, oy, W, H, "#dce9ef", 'rx="6"'))
        out, P = iso(ox + W / 2, oy + 232, k, boxes)
        body += out if tie is None else ring(out, P, tie)
        body += [rect(ox, oy + H - 96, W, 96, "#fffdf8", 'rx="6"'), text(ox + 14, oy + H - 71, title, 17, weight=700), text(ox + 14, oy + H - 50, what, 14, "#4b4f49"),
                 rect(ox + 12, oy + H - 39, W - 24, 28, "#2a2436", 'rx="3"'), text(ox + 22, oy + H - 20, says, 13.5, "#f3e9dc")]
    save("strip", 3 * W + 80, 2 * H + 60, body, t("What the player sees and does", "Ce que le joueur voit et fait"))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    today(), tiers(), reach(), strip()
    grid = pad_cells()
    print("pad columns", len(grid), "x", min(x for x, _ in grid), max(x for x, _ in grid), "z", min(z for _, z in grid), max(z for _, z in grid))
    for level in CELLS:
        inside = sum(len(h) for (x, z), h in CELLS[level].items() if PAD[0] <= x < PAD[2] and PAD[1] <= z < PAD[3])
        print("level", level, "ground columns", len(CELLS[level]), "part blocks", sum(map(len, CELLS[level].values())), "of them over the pad's box", inside)
