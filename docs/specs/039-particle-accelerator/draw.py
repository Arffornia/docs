#!/usr/bin/env python3
"""Draw the plans of spec 039 and check its ring numbers: python3 -B draw.py <output dir> <en|fr>"""
import math
import sys
from pathlib import Path

OUT, FR = Path(sys.argv[1]), sys.argv[2] == "fr"
INK, SOFT, PAPER, GRASS = "#23262b", "#5b6057", "#f3f0e8", "#dfe5d3"
GOLD, TEAL, COPPER, ORANGE, DARK, BEAM, WAFER = "#d9a441", "#1e9488", "#b5573a", "#e7772a", "#4a4742", "#7d4bd0", "#33586b"


def t(en, fr):
    return fr if FR else en


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" {extra}/>'


def text(x, y, s, size=14, fill=INK, anchor="start", weight=400):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def lines(x, y, rows, size=14, fill=INK, anchor="start"):
    return "".join(text(x, y + i * (size + 5), row, size, fill, anchor) for i, row in enumerate(rows))


def line(x1, y1, x2, y2, colour=INK, width=1.5, extra=""):
    return f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{colour}" stroke-width="{width}" fill="none" {extra}/>'


def save(file, w, h, body, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" '
           f'font-family="system-ui, Segoe UI, Roboto, sans-serif">{rect(0, 0, w, h, PAPER)}{"".join(body)}</svg>\n')
    (OUT / f"{file}.{'fr' if FR else 'en'}.svg").write_text(svg)


def detector(ox, ground, k, layers=4, gap=1.0, left=GOLD, right=GOLD):
    """Side view, 7 blocks along the beam and 5 high. `ox` is the left edge, `k` the pixels of a block."""
    def box(x, y, w, h, fill, extra=f'stroke="{INK}" stroke-width="1"'):
        return rect(ox + x * k, ground - (y + h) * k, w * k, h * k, fill, extra)
    out = [box(0, 0, 7, .4, DARK), box(1.2, .4, 4.6, .3, "#8a8f86")]
    for side in (0, 1):
        def put(x, y, w, h, fill):
            out.append(box(7 - x - w if side else x, y, w, h, fill))
        put(0, .4, 1, 1.6, DARK)
        put(.1, 1.6, .9, 1.8, DARK)
        if layers >= 4:
            put(0, .4, .5, 4.6, ORANGE)
        if layers >= 3:
            put(.5, .4, .5, 4.2, COPPER)
        face = (7 - gap) / 2
        put(1, 2.2, face - 1, .6, "#8a8f86")
        if layers >= 2:
            put(face - 1.0, .75, .25, 3.5, TEAL)
        put(face - .75, 1, .4, 3, right if side else left)
        put(face - .35, 1.4, .35, 2.2, right if side else left)
    return out


def beam(x1, x2, y, k):
    return rect(x1, y - .09 * k, x2 - x1, .18 * k, BEAM)


def jaws():
    out = [text(30, 36, t("One look at the jaws tells you what to do", "Un coup d'œil aux mâchoires dit quoi faire"), 20, weight=700)]
    cases = [
        (t("Too weak", "Trop faible"), t("Particles bounce back.", "Les particules rebondissent."), t("Entry jaw lights up: more power", "Mâchoire d'entrée allumée : plus fort"), "low"),
        (t("Right", "Juste"), t("They stop inside the crystal.", "Elles s'arrêtent dans le cristal."), t("Both jaws dark, the wafer shines", "Mâchoires éteintes, la plaque brille"), "ok"),
        (t("Too strong", "Trop fort"), t("They go straight through.", "Elles traversent."), t("Exit jaw lights up: less power", "Mâchoire de sortie allumée : moins fort"), "high"),
    ]
    for i, (name, what, see, kind) in enumerate(cases):
        ox, k, ground = 40 + i * 360, 42, 330
        y, mid, lit, off = ground - 2.5 * k, ox + 3.5 * k, "#ffe08a", "#8d6d33"
        out += [rect(ox - 14, 60, 326, 350, GRASS, 'rx="4"'), text(ox, 92, name, 19, weight=700)]
        out += detector(ox, ground, k, 1, 1.6, lit if kind == "low" else off, lit if kind == "high" else off)
        out.append(beam(ox - 14, mid - 8, y, k))
        out.append(rect(mid - 7, y - 46, 14, 92, "#bfe9ff" if kind == "ok" else WAFER, f'stroke="{INK}" stroke-width="1.5"'))
        for dy in (-26, -9, 9, 26):
            if kind == "low":
                out.append(line(mid - 9, y + dy / 3, mid - 34, y + dy, BEAM, 4))
            elif kind == "high":
                out.append(line(mid + 9, y + dy / 3, mid + 34, y + dy, BEAM, 4))
            else:
                out.append(rect(mid - 3, y + dy - 3, 6, 6, BEAM))
        out += [text(ox, 362, what, 14.5), text(ox, 386, see, 14.5, weight=700)]
    save("jaws", 1120, 430, out, t("Three beam strengths seen in the gap", "Trois forces de faisceau vues entre les mâchoires"))


def ring():
    out = [text(30, 36, t("The team draws the ring. Only three machines are fixed", "L'équipe dessine l'anneau. Seules trois machines sont fixes"), 20, weight=700), rect(30, 56, 640, 520, GRASS, 'rx="4"')]
    cx, cy, k = 350, 316, 11
    r = 15 / (2 * math.sin(math.pi / 8)) * k
    points = [(cx + r * math.cos(math.radians(22.5 + 45 * i)), cy + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    out += [rect(cx - 10 * k, cy - 6 * k, 20 * k, 13 * k, "#cfc8b8", f'stroke="{INK}" stroke-dasharray="6 5"'), text(cx, cy + 6, t("the team's base", "la base de l'équipe"), 15, anchor="middle")]
    out.append(f'<path d="M{" L".join(f"{x:g} {y:g}" for x, y in points)}Z" fill="none" stroke="{BEAM}" stroke-width="5"/>')
    for i, (x, y) in enumerate(points):
        if i != 1:
            out.append(rect(x - 6, y - 6, 12, 12, ORANGE, f'stroke="{INK}"'))
    ix, iy = points[1]
    out.append(rect(ix - 1.5 * k, iy - 1.5 * k, 3 * k, 3 * k, DARK, f'stroke="{INK}"'))
    top, right = (points[5][1] + points[6][1]) / 2, (points[7][0] + points[0][0]) / 2
    out += [rect(cx - 3.5 * k, top - 2.5 * k, 2 * k, 5 * k, GOLD, f'stroke="{INK}"'), rect(cx + 1.5 * k, top - 2.5 * k, 2 * k, 5 * k, GOLD, f'stroke="{INK}"'), rect(cx - 2, top - 14, 4, 28, WAFER)]
    out += [rect(right - 1.5 * k, cy - 1.5 * k, 3 * k, 3 * k, TEAL, f'stroke="{INK}"')]
    legend = [
        (DARK, t("Injector, 3 x 3 x 3", "Injecteur, 3 x 3 x 3"), t("fires the beam, holds the dial", "tire le faisceau, porte le réglage")),
        (GOLD, t("Detector, 7 x 5 x 5", "Détecteur, 7 x 5 x 5"), t("the jaws: they look", "les mâchoires : elles regardent")),
        (TEAL, t("Target Station, 3 x 3 x 3", "Station de tir, 3 x 3 x 3"), t("the wheel: it makes, in volume", "la roue : elle fabrique, en nombre")),
        (ORANGE, t("Pylons, 1 x 1", "Pylônes, 1 x 1"), t("placed where the team wants", "posés où l'équipe veut")),
        ("#cfc8b8", t("Everything else", "Tout le reste"), t("hall, bridges, walls: the player's", "hall, ponts, murs : au joueur")),
    ]
    for i, (colour, name, role) in enumerate(legend):
        y = 100 + i * 74
        out += [rect(700, y - 18, 26, 26, colour, f'stroke="{INK}"'), text(740, y - 3, name, 16, weight=700), text(740, y + 18, role, 14.5, SOFT)]
    out += [lines(700, 490, t(["Stage 8 ring: 120 blocks of beam,", "7 pylons, about 40 blocks across.", "Drawn to scale, seen from above."], ["Anneau de l'étape 8 : 120 blocs de", "faisceau, 7 pylônes, 40 blocs de large.", "À l'échelle, vu d'en haut."]), 14.5, SOFT)]
    save("ring", 1030, 600, out, t("Ring seen from above", "Anneau vu d'en haut"))


def stages():
    out = [text(30, 36, t("One detector. Each layer sees one more thing, and opens one product", "Un seul détecteur. Chaque couche voit une chose de plus et ouvre un produit"), 20, weight=700)]
    data = [
        (8, GOLD, t("Gold: too weak, too strong?", "Or : trop faible, trop fort ?"), t("Transistor", "Transistor"), t("now", "maintenant")),
        (9, TEAL, t("Crystals: how deep?", "Cristaux : à quelle profondeur ?"), t("Chip, in two depths", "Puce, sur deux profondeurs"), t("later", "plus tard")),
        (10, COPPER, t("Coils: heavy or light?", "Bobines : lourd ou léger ?"), t("Pure silicon", "Silicium pur"), t("later", "plus tard")),
        (11, ORANGE, t("Outer frame: exactly one?", "Grand cadre : un seul atome ?"), t("Quantum chip", "Puce quantique"), t("later", "plus tard")),
    ]
    for i, (stage, colour, sees, gives, when) in enumerate(data):
        ox, k = 34 + i * 290, 36
        out += [rect(ox - 8, 58, 276, 350, GRASS, 'rx="4"'), text(ox + 4, 90, t(f"Stage {stage}", f"Étape {stage}"), 19, weight=700), text(ox + 256, 90, when, 15, SOFT, "end")]
        out += detector(ox + 4, 306, k, i + 1, 1.2)
        out += [beam(ox - 8, ox + 268, 306 - 2.5 * k, k * .8), rect(ox + 4, 324, 14, 14, colour, f'stroke="{INK}"'), text(ox + 25, 336, sees, 13.5), text(ox + 4, 366, t("opens", "ouvre"), 13.5, SOFT), text(ox + 4, 390, gives, 17, weight=700)]
    save("stages", 1186, 428, out, t("The detector from stage 8 to stage 11", "Le détecteur de l'étape 8 à l'étape 11"))


def plan():
    out = [text(30, 36, t("The first detector: sizes and moving parts", "Le premier détecteur : tailles et pièces qui bougent"), 20, weight=700), rect(30, 56, 1060, 440, GRASS, 'rx="4"')]
    ox, k, ground = 200, 62, 430
    for i in range(8):
        out.append(line(ox + i * k, ground - 5 * k, ox + i * k, ground, "#c3ccb2", 1))
    for i in range(6):
        out.append(line(ox, ground - i * k, ox + 7 * k, ground - i * k, "#c3ccb2", 1))
    y, mid = ground - 2.5 * k, ox + 3.5 * k
    out += [beam(30, 760, y, k)] + detector(ox, ground, k, 1, 3) + [beam(mid - 1.5 * k, mid + 1.5 * k, y, k)]
    out.append(rect(mid - 6, y - 40, 12, 80, WAFER, f'stroke="{INK}" stroke-width="1.5"') + rect(mid - 4, y + 40, 8, 1.95 * k - 40, "#8a8f86"))
    for sign in (-1, 1):
        x = mid + sign * 1.4 * k
        out.append(line(x, y - 100, x - sign * 46, y - 100, INK, 3) + f'<path d="M{x - sign * 58:g} {y - 100:g}l{sign * 14} -7v14z" fill="{INK}"/>')
    out.append(text(mid, y - 116, t("each slides 1 block", "chacune glisse d'un bloc"), 14, anchor="middle", weight=700))
    out += [text(mid, ground + 26, t("7 blocks along the beam", "7 blocs dans le sens du faisceau"), 15, anchor="middle"), text(ox - 14, ground - 5 * k + 14, t("5 high", "5 de haut"), 15, anchor="end")]
    fx, fk = 800, 50
    for w, colour in ((5, "#e6e1d5"), (3, GOLD), (2.2, GOLD)):
        h = w if w < 5 else 5
        out.append(rect(fx + (5 - w) / 2 * fk, ground - 2.5 * fk - h / 2 * fk, w * fk, h * fk, colour, f'stroke="{INK}" stroke-width="1"' + (' stroke-dasharray="6 5"' if w == 5 else "")))
    out += [rect(fx, ground - .4 * fk, 5 * fk, .4 * fk, DARK), rect(fx + 2.35 * fk, ground - 2.65 * fk, .3 * fk, .3 * fk, BEAM)]
    out += [text(fx + 2.5 * fk, ground + 26, t("5 blocks wide", "5 blocs de large"), 15, anchor="middle"), text(fx + 2.5 * fk, ground - 5 * fk + 24, t("kept free for the next layers", "place des couches suivantes"), 14, SOFT, "middle")]
    out.append(text(44, 480, t("The beam runs through the third block above the floor, like the pylons.", "Le faisceau passe dans le troisième bloc au-dessus du sol, comme sur les pylônes."), 14.5, SOFT))
    save("detector", 1120, 516, out, t("Side and front view of the first detector", "Le premier détecteur de côté et de face"))


GAIN, BEND, LAPS = 100, 4, 8


def energy(length, levels, bends):
    """The proposed ceiling for a regular ring: a sharp bend costs the square of its angle."""
    return max(0, min(1000, levels * GAIN * min(1, length / 480) - bends * (360 / bends / 45) ** 2 * BEND))


def check():
    rows = [(100, 120, 6, 8, True), (100, 120, 4, 8, False), (250, 200, 8, 12, True), (500, 320, 8, 16, True), (500, 200, 14, 12, True),
            (800, 480, 9, 24, True), (800, 280, 16, 16, True), (800, 480, 8, 24, False)]
    for goal, length, levels, bends, enough in rows:
        got = energy(length, levels, bends)
        assert (got >= goal) == enough, (goal, length, levels, bends, got)
        print(f"goal {goal}: {length} blocks, {bends} bends, {levels} levels, {max(0, math.ceil((levels - 8) / 8))} cooler, "
              f"{got:.0f} energy, {levels * 40} FE/t, {LAPS * length / 64:.0f} s")


jaws(), ring(), stages(), plan(), check()
