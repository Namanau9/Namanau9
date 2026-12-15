"""Screen-print plates for the README and the playable world."""

from html import escape
from pathlib import Path
from random import Random
from collections import Counter

K, P, Y, O, V, G = "#111111", "#E8E6DF", "#E5FF00", "#FF5722", "#9D4EDD", "#777777"
root = Path("docs/art")


def box(x, y, w, h, c=K, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'


def line(d, c=K, w=4, fill="none", extra=""):
    return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" {extra}/>'


def label(x, y, s, size=20, c=P, anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-weight="bold" text-anchor="{anchor}" font-size="{size}" fill="{c}">{escape(str(s))}</text>'


def group(x, y, s, z=1):
    return f'<g transform="translate({x} {y}) scale({z})">{s}</g>'


def save(name, h, s, w=1000, bg=K):
    (root / (name + ".svg")).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        + box(0, 0, w, h, bg)
        + s
        + "</svg>\n",
        encoding="utf8",
    )


def stripes(x, y, n, h, c):
    return "".join(line(f"M{x + 18 * i} {y + h}l12 -{h}", c, 9) for i in range(n))


def pixels(rows, c=Y):
    return "".join(
        box(x, y, 1, 1, [K, c, P, O, V][int(v)])
        for y, row in enumerate(rows.split("/"))
        for x, v in enumerate(row)
        if v != "."
    )


runner = "..0000../.000000./00000000/.033333./.020020./..0000../0111100./00110000/20110002/.000000./.00..00./.11..11."
# The origin of each station is shared with the collision and travel logic.
coords = [
    [100, 140],
    [300, 140],
    [500, 140],
    [700, 140],
    [900, 140],
    [900, 410],
    [700, 410],
    [500, 410],
    [300, 410],
    [100, 410],
]


def map_art():
    rng = Random(91)
    s = box(0, 0, 1000, 560, "#222126")
    for x in range(0, 1000, 20):
        s += box(x, 0, 1, 560, "#37353a") + box(0, x, 1000, 1, "#37353a")
    for i in range(85):
        x = rng.randrange(1000)
        y = rng.choice(
            [rng.randrange(60), rng.randrange(485, 560), rng.randrange(235, 305)]
        )
        s += line(f"M{x} {y}l19 -28 20 28z", "#444148", 2, "#302d32") + line(
            f"M{x + 19} {y - 28}l-5 18 11 -6", G, 2
        )
    road = "M100 140H900V410H100Z M300 140V410M500 140V410M700 140V410"
    s += (
        line(road, K, 30)
        + line(road, "#a8a397", 16)
        + line(road, K, 3, extra='stroke-dasharray="10 8"')
    )
    for i, (x, y) in enumerate(coords):
        c = [Y, Y, V, O, O, Y, Y, O, V, P][i]
        t = line("M-75 7L-50 -15H54L75 7 52 26H-54Z", K, 6, c)
        if i == 1:
            for a, b in [(-31, -9), (28, -16), (-3, 0)]:
                t += group(
                    a,
                    b,
                    box(-5, -22, 10, 30)
                    + line("M-25 -14L-12 -40H-20L0 -87 20 -40H12L25 -14Z", K, 5, c)
                    + line("M0 -65V-20", K, 4),
                )
        elif i == 2:
            for a, b in [
                (-49, -44),
                (0, -92),
                (40, -54),
                (6, -32),
                (-28, -10),
                (36, 0),
            ]:
                t += (
                    line(f"M0 -40L{a} {b}", c, 5)
                    + box(a - 10, b - 10, 20, 20)
                    + box(a - 6, b - 6, 12, 12, c)
                )
        elif i in [4, 7]:
            t += (
                line("M-63 0L-44 -55 -20 -46 0 -78 20 -46 44 -55 63 0Z", K, 6, c)
                + box(-21, -32, 42, 40)
                + stripes(-16, -27, 2, 10, O)
            )
            if i == 7:
                t += line("M-44 -76L44 3M44 -76L-44 3", P, 7)
        elif i == 9:
            t += label(0, 0, "?", 115, c, "middle")
        else:
            for j in [-1, 1, 0]:
                h = [86, 0, 0, 64, 0, 100, 82, 0, 76][i] - abs(j) * 22
                a = j * 36 - 18
                t += (
                    box(a - 3, -h - 4, 42, h + 10)
                    + box(a, -h, 36, h, c)
                    + box(a + 24, -h, 12, h, G)
                )
                for b in range(-h + 6, -8, 13):
                    t += box(a + 4, b, 14, 7)
                if i == 0:
                    t += line(f"M{a} {-h}l16 -24 19 24z", K, 4, O)
                if i == 3:
                    t += box(a, -h - 12, 10, 15) + box(a + 25, -h - 12, 10, 15)
            if i == 6:
                t += box(-9, -64, 18, 47, P) + box(-24, -49, 48, 18, P)
            if i == 5:
                t += line("M0 -98v-28l22 8 -22 7", O, 4, O)
        t += box(-87, 28, 174, 34) + label(
            0,
            52,
            f"{i + 1:02} "
            + [
                "CITADEL",
                "FOREST",
                "WASTES",
                "FORT",
                "MINES",
                "FRONTIER",
                "GUILD",
                "ARENA",
                "ARCHIVE",
                "UNKNOWN",
            ][i],
            19,
            P if c == V else c,
            "middle",
        )
        s += group(x, y, t)
    s += (
        box(343, 253, 314, 43)
        + label(500, 282, "BLR  /  THE OUTER RING", 21, Y, "middle")
        + stripes(24, 521, 8, 18, Y)
        + label(973, 542, "GRID 12Â° N   +   77Â° E", 18, P, "end")
    )
    save("ring", 560, s)


icons = [
    "M9 61L51 8 63 5 60 20 16 67Z M5 45L28 68",
    "M34 27L10 61 18 68 43 33 M12 15L27 2 65 28 51 47Z",
    "M45 4L15 37H32L22 68 59 25H39Z",
    "M5 13L35 4 65 13 57 47 35 66 13 47Z M35 7V60",
    "M4 19L35 4 66 19V52L35 67 4 52Z M4 19L35 35 66 19M35 35V67M20 12L50 27",
    "M11 32A25 25 0 1 1 15 52L24 46A15 15 0 1 0 21 32H30L16 44 1 32Z",
    "M16 65V49L4 29 14 23 21 32V9H31V26H35V4H45V26H49V11H59V42L50 51V65Z M17 53H50",
    "M4 35L35 5 66 35 35 65Z M21 35L35 21 49 35 35 49Z",
    "M4 9H66V59H4Z M14 20L26 32 14 44M32 44H53",
    "M24 5H46V23L61 42V61H9V42L24 23Z M10 43H60",
    "M15 5H62L52 63H7Z M21 20H51M18 31H48M16 42H40",
    "M4 8H52V64H4Z M15 9V63M31 50L55 15 64 22 40 54Z",
]


def plates(d):
    map_art()
    for night in [True, False]:
        bg, fg = (K, Y) if night else (P, K)
        save(
            "boot" + str(int(night)),
            50,
            label(
                15,
                33,
                "AU / 09   +   BENGALURU, IN   //   BUILDING. LEARNING. EVOLVING.",
                19,
                fg,
            )
            + stripes(820, 13, 9, 23, fg)
            + '<rect x="817" width="0" height="50" fill="'
            + bg
            + '"><animate attributeName="width" from="183" to="0" dur="1.5s" fill="freeze"/></rect>',
            bg=bg,
        )
    for name, title in [
        ("play", "PLAY THE ADVENTURE"),
        ("guild", "AUG 2026     +     ZENERA LABS     +     OCT 2026"),
        ("contact", "COMMS    //    SUMMON THE PLAYER"),
        ("off", "OFF DUTY    /    SAVE POINT 09"),
    ]:
        s = (
            group(23, 12, pixels(runner), 5)
            + label(100, 55, title, 27 if name == "guild" else 36, Y)
            + stripes(865, 23, 6, 38, O)
        )
        if name == "play":
            s += line("M780 22L810 42 780 62Z", Y, 3, Y)
        if name == "contact":
            s += line("M794 41h12l6 -15 10 33 8 -18h15", P)
        if name == "off":
            s += group(749, 9, line(icons[11], K, 4, P), 0.9)
        if name == "guild":
            s += line("M49 104H936", G, 6)
            for x, t in [(49, "JOIN"), (388, "SCHEMA + CI"), (784, "COMPLETE")]:
                s += box(x, 95, 18, 18, Y) + label(x, 145, t, 21)
            save(name, 165, s)
        else:
            save(name, 84, s)
    s = ""
    for i, (name, _) in enumerate(d["items"]):
        c = [Y, P, O, P][i % 4]
        s += group(
            7 + i % 4 * 248,
            7 + i // 4 * 155,
            box(0, 0, 241, 148, "#29282b")
            + box(0, 0, 5, 148, c)
            + label(16, 28, f"{i + 1:02}", 18, c)
            + group(84, 12, line(icons[i], K, 5, c), 1.15)
            + label(119, 126, name.upper(), 18, P, "middle"),
        )
    save("gear", 472, s)
    s = (
        line("M500 40V430", G, 8)
        + box(420, 3, 160, 50, Y)
        + label(500, 37, "AU / 09", 26, K, "middle")
    )
    for i, (name, a, b) in enumerate(d["skills"]):
        x, y = 18 + 544 * (i % 2), 68 + 153 * (i // 2)
        s += line(f"M{x + 210} {y + 60}H500", Y, 5) + box(490, y + 49, 20, 20, Y)
        s += group(
            x,
            y,
            box(0, 0, 420, 132, P)
            + group(9, 29, line(icons[[0, 2, 6, 3, 7, 4][i]], K, 4, O))
            + label(95, 37, name.upper(), 23, K)
            + label(95, 75, a, 20, K)
            + label(95, 104, b, 20, K),
        )
    save("tree", 515, s)
    s = ""
    for i, art in enumerate(
        [
            "..1...1../.1111111./110010011/111111111/.1100011./..11111../...1.1...",
            "...333.../.3333333./33.000.33/3.02220.3/33.000.33/.3333333./..3...3..",
            "4..444..4/444444444/.4224224./..44444../.44...44./44.444.44/4.......4",
        ]
    ):
        s += group(115 + 333 * i, 14, pixels(art), 12) + label(
            166 + i * 333,
            132,
            ["01  FLICKER", "02  THE ECHO", "03  FALSE ORACLE"][i],
            22,
            P,
            "middle",
        )
    save("boss", 154, s)
    s = ""
    for i, mark in enumerate(["01", "02", "A+", "AI", "R", "PR"]):
        s += group(
            22 + 164 * i,
            13,
            line(
                [
                    "M6 9H114V42L71 72V91H96V106H24V91H49V72L6 42Z",
                    "M13 0H107L94 65 60 106 26 65Z",
                    "M60 0L79 30 118 39 91 68 94 106 60 90 26 106 29 68 2 39 41 30Z",
                ][i % 3],
                K,
                4,
                [Y, P, O][i % 3],
            )
            + label(60, 56, mark, 28, K, "middle"),
        )
    save("trophies", 135, s)


def stats(a):
    own = [r for r in a["repos"] if not r[3]]
    xp = a["commits"] + 10 * a["merged"] + 5 * len(own)
    s = label(26, 47, f"LEVEL {1 + xp // 100:02}   /   {xp} XP", 31, Y) + label(
        973, 44, "PUBLIC LOG   //   " + a["date"], 22, P, "end"
    )
    width = (xp % 100) * 9.48
    s += (
        box(26, 68, 948, 14, G)
        + f'<rect x="26" y="68" height="14" width="{width}" fill="{Y}"><animate attributeName="width" from="0" to="{width}" dur="2s"/></rect>'
    )
    for i, v in enumerate(a["levels"]):
        s += box(
            26 + 18 * (i // 7),
            112 + 18 * (i % 7),
            15,
            15,
            ["#323236", G, V, O, Y][int(v)],
        )
    s += (
        '<g><animateTransform attributeName="transform" type="translate" values="0 0;910 0;0 0" dur="28s" repeatCount="indefinite"/>'
        + group(25, 192, pixels(runner), 4)
        + "</g>"
    )
    for i, (n, t) in enumerate(
        [
            (len(a["repos"]), "PUBLIC REPOS"),
            (a["commits"], "COMMITS"),
            (a["pr_count"], "PRS FILED"),
            (a["merged"], "MERGED"),
        ]
    ):
        s += label(26 + 245 * i, 290, n, 36, Y) + label(26 + 245 * i, 320, t, 20)
    langs = Counter(r[1] or "Unlisted" for r in own)
    for i, (language, n) in enumerate(langs.most_common()):
        y = 362 + i * 29
        s += (
            label(26, y, language, 19)
            + box(270, y - 16, 615 * n / len(own), 16, [O, Y, V, P][i % 4])
            + label(965, y, n, 19, P, "end")
        )
    save("xp", 367 + 29 * len(langs), s)
    return xp, langs
