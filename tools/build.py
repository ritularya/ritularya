#!/usr/bin/env python3
"""Builds every SVG in ../assets, in a light and a dark variant.

    python3 tools/build.py            # SVGs only (stdlib)
    python3 tools/build.py --avatar   # also the PNG avatar (needs Pillow)

All copy that appears inside the artwork lives in CONTENT below. Edit it,
run the script, commit the assets.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pixelfont as pf  # noqa: E402
import sprites as S  # noqa: E402

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

# ==========================================================================
# CONTENT: everything you might want to reword lives here.
# ==========================================================================
CONTENT = {
    # Your quote. It is wrapped automatically (desktop and mobile versions).
    "quote": "Your favourite quote goes here: a line you keep coming back to.",
    "quote_by": "— someone wise",
    "designation": "RESEARCH AND DEVELOPMENT",
    "descriptors": (("SOFTWARE ENGINEER",), ("RDMA PROTOCOLS", "ILLUSTRATOR")),
    "experience": [
        {
            "bar": "NOW.LOG",
            "role": "R&D Engineer 1, Software",
            "org": "Keysight Technologies, Kolkata",
            "when": "August 2025 – Present",
            "lines": ["Writing C conformance tests for Meta-RoCE."],
        },
        {
            "bar": "BEFORE.LOG",
            "role": "R&D Intern",
            "org": "Keysight Technologies, Kolkata",
            "when": "July 2024 – July 2025",
            "lines": ["Helped move Soft-RoCE out of the kernel",
                      "into a multithreaded implementation."],
        },
    ],
}

# ==========================================================================
# THEMES
# Light: soft pastel pink & blue, navy ink for contrast.
# Dark: the original neon relationships, lifted slightly lighter and softer.
# ==========================================================================
LIGHT = dict(
    name="light",
    card="#FFFBF5", card2="#FDF1EA", line="#262A56", text="#262A56",
    muted="#5D618F", pink="#F7C3D9", pink2="#C2588C", cyan="#C2E4F3",
    cyan2="#4A92B6", yellow="#F6C866", shadow="#262A56",
    bar="#F8CADF", bar2="#C6E6F4", bartext="#262A56", btn="#FFFBF5",
    skyA="#FCEFF5", skyB="#EAF4FB", grid="#EDBFD4", gridop="0.6",
    name1="#262A56", name2="#F2AFCD", name3="#A9D6EA", screen="#20244F",
    ico_c="#C2E4F3", ico_p="#F4B5D0",
)
DARK = dict(
    name="dark",
    card="#15183A", card2="#1E2250", line="#A3AAFF", text="#F5F0FF",
    muted="#B3B8E2", pink="#FF97C7", pink2="#FFA9D2", cyan="#8EE5F5",
    cyan2="#9FEAF8", yellow="#FFD77A", shadow="#FF97C7",
    bar="#FF9DCB", bar2="#90E3F4", bartext="#14162E", btn="#FFE6F2",
    skyA="#251C55", skyB="#0E2546", grid="#FF97C7", gridop="0.35",
    name1="#FFF4E6", name2="#FF86BE", name3="#6DD6EE", screen="#0B0D24",
    ico_c="#8EE5F5", ico_p="#FF97C7",
)
THEMES = (LIGHT, DARK)

CAT = {"k": "#262A56", "o": "#F29B4B", "d": "#D9722F", "w": "#FFF7EE",
       "p": "#FF8DBF", "b": "#FFB3D1", "l": "#F8C08A", "c": "#62CDEB", "y": "#FFCB52"}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',Palatino,'Times New Roman',serif"


def icon_palette(T):
    return {"k": T["line"] if T["name"] == "dark" else "#262A56",
            "c": T["ico_c"], "w": "#FFFDF8", "p": T["ico_p"], "y": "#FFCB52",
            "n": "#262A56", "o": "#F29B4B", "d": "#D9722F"}


# ==========================================================================
# SVG helpers
# ==========================================================================
def f(v):
    return pf.fmt(v)


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def pixels(grid, pal, x, y, u, overlays=(), cls=None, extra=None):
    """Pixel grid -> <g> of one <path> per colour (horizontal runs merged)."""
    w = max(len(r) for r in grid)
    g = [list(r.ljust(w, ".")) for r in grid]
    if extra:
        eg, (ox, oy) = extra
        while len(g) < oy + len(eg):
            g.append(["."] * w)
        for r in g:
            while len(r) < ox + max(len(e) for e in eg):
                r.append(".")
        for yy, row in enumerate(eg):
            for xx, ch in enumerate(row):
                if ch != ".":
                    g[oy + yy][ox + xx] = ch
    for (cx, cy, ch) in overlays:
        g[cy][cx] = ch
    runs = {}
    for r, row in enumerate(g):
        c = 0
        while c < len(row):
            ch = row[c]
            if ch == ".":
                c += 1
                continue
            s = c
            while c < len(row) and row[c] == ch:
                c += 1
            runs.setdefault(ch, []).append(
                f"M{f(x + s * u)} {f(y + r * u)}h{f((c - s) * u)}v{f(u)}h-{f((c - s) * u)}z")
    body = "".join(f'<path fill="{pal[k]}" d="{"".join(v)}"/>' for k, v in runs.items())
    c = f' class="{cls}"' if cls else ""
    return f"<g{c}>{body}</g>"


def overlay_only(cells, pal, x, y, u, cls):
    """Draw only a set of (col,row,key) cells: used for blink / ear frames."""
    runs = {}
    for (cx, cy, ch) in cells:
        if ch == ".":
            continue
        runs.setdefault(ch, []).append(f"M{f(x + cx * u)} {f(y + cy * u)}h{f(u)}v{f(u)}h-{f(u)}z")
    body = "".join(f'<path fill="{pal[k]}" d="{"".join(v)}"/>' for k, v in runs.items())
    return f'<g class="{cls}">{body}</g>'


def ptext(text, x, y, s, fill, anchor="start", extra=""):
    w = pf.width(text, s)
    if anchor == "middle":
        x -= w / 2
    elif anchor == "end":
        x -= w
    return f'<path fill="{fill}" d="{pf.path(text, x, y, s)}"{extra}/>'


def text(x, y, s, size, fill, family=SANS, weight=400, anchor="start", italic=False, extra=""):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{st}{extra}>{esc(s)}</text>')


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"{extra}/>'


def box(x, y, w, h, fill, line, t=2):
    """A crisp bordered box (border drawn as fills, so no half-pixel blur)."""
    return rect(x, y, w, h, line) + rect(x + t, y + t, w - 2 * t, h - 2 * t, fill)


def sparkle(x, y, u, color, delay=0.0, dur=3.2, big=4):
    """A pixel twinkle centred on (x, y): grows 1 -> big -> 1 then rests."""
    out = []
    sizes = [s for s in (1, 2, 3, 4) if s <= big]
    for s in sizes:
        grid = S.SPARKLE[s]
        n = len(grid)
        gx, gy = x - n * u / 2, y - n * u / 2
        cells = "".join(
            f"M{f(gx + c * u)} {f(gy + r * u)}h{f(u)}v{f(u)}h-{f(u)}z"
            for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "x")
        out.append(f'<path class="tw{s}{"" if big == 4 else "s"}" fill="{color}" d="{cells}" '
                   f'style="animation-duration:{dur}s;animation-delay:-{delay}s"/>')
    return "<g>" + "".join(out) + "</g>"


SPARKLE_CSS = """
.tw1,.tw2,.tw3,.tw4,.tw1s,.tw2s,.tw3s{animation-timing-function:step-end;animation-iteration-count:infinite;opacity:0}
.tw3,.tw2s{opacity:1}
.tw1{animation-name:tw1}.tw2{animation-name:tw2}.tw3{animation-name:tw3}.tw4{animation-name:tw4}
.tw1s{animation-name:tw1}.tw2s{animation-name:tw2}.tw3s{animation-name:tw3s}
@keyframes tw1{0%{opacity:1}10%{opacity:0}62%{opacity:1}70%{opacity:0}100%{opacity:0}}
@keyframes tw2{0%{opacity:0}10%{opacity:1}20%{opacity:0}52%{opacity:1}62%{opacity:0}100%{opacity:0}}
@keyframes tw3{0%{opacity:0}20%{opacity:1}30%{opacity:0}42%{opacity:1}52%{opacity:0}100%{opacity:0}}
@keyframes tw4{0%{opacity:0}30%{opacity:1}42%{opacity:0}100%{opacity:0}}
@keyframes tw3s{0%{opacity:0}20%{opacity:1}52%{opacity:0}100%{opacity:0}}
"""


def frames_css(cls, windows, dur, rest_visible):
    """CSS that shows `.cls` only inside the given [start, end) % windows.

    `rest_visible` is the state used when animation is off (reduced motion).
    """
    def on(p):
        return any(a <= p < b for a, b in windows)
    pts = sorted({0, 100} | {a for a, _ in windows} | {b for _, b in windows})
    kf = "".join(f"{p}%{{opacity:{1 if on(p if p < 100 else 0) else 0}}}" for p in pts)
    base = 1 if rest_visible else 0
    return (f".{cls}{{opacity:{base};animation:{cls} {dur}s step-end infinite}}"
            f"@keyframes {cls}{{{kf}}}")


def hand_marks(x, y, color, rot=0, scale=1.0, cls="boil"):
    """Three short hand-drawn emphasis strokes radiating from (x, y).

    Two slightly different drawings alternate ("line boil"), the way a
    hand-drawn animation wobbles.
    """
    a = ("M0 -6 Q1 -15 -1 -24", "M9 -2 Q16 -9 21 -16", "M12 9 Q20 8 28 6")
    b = ("M-1 -6 Q-1 -15 0 -25", "M9 -3 Q15 -10 22 -15", "M12 8 Q21 9 28 8")
    def g(paths, c):
        d = " ".join(paths)
        return (f'<path class="{c}" d="{d}" fill="none" stroke="{color}" stroke-width="3.2" '
                f'stroke-linecap="round"/>')
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({rot}) scale({scale})">'
            f'{g(a, cls + "A")}{g(b, cls + "B")}</g>')


BOIL_CSS = (frames_css("boilA", [(0, 50)], 1.2, True) +
            frames_css("boilB", [(50, 100)], 1.2, False))


def squiggle(x, y, w, color, sw=3):
    """Hand-drawn underline."""
    pts = []
    n = max(3, int(w // 22))
    step = w / n
    d = f"M{f(x)} {f(y)}"
    for i in range(n):
        x1 = x + step * (i + 0.5)
        y1 = y + (-3.5 if i % 2 == 0 else 3.5)
        x2 = x + step * (i + 1)
        d += f" Q{f(x1)} {f(y1)} {f(x2)} {f(y + (0.6 if i % 2 else -0.4))}"
    pts.append(d)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>')


def hand_circle(cx, cy, rx, ry, color, sw=2.6):
    """A loose, not-quite-closed hand-drawn ellipse."""
    d = (f"M{f(cx - rx * 0.2)} {f(cy - ry * 1.02)} "
         f"C{f(cx + rx * 0.75)} {f(cy - ry * 1.1)} {f(cx + rx * 1.08)} {f(cy - ry * 0.25)} {f(cx + rx * 0.98)} {f(cy + ry * 0.2)} "
         f"C{f(cx + rx * 0.85)} {f(cy + ry * 1.05)} {f(cx - rx * 0.5)} {f(cy + ry * 1.12)} {f(cx - rx * 0.97)} {f(cy + ry * 0.35)} "
         f"C{f(cx - rx * 1.12)} {f(cy - ry * 0.5)} {f(cx - rx * 0.55)} {f(cy - ry * 1.0)} {f(cx + rx * 0.25)} {f(cy - ry * 1.12)}")
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round"/>')


BTN_GLYPHS = {
    "min": ["......", "......", "......", "......", "######", "......"],
    "max": ["######", "#....#", "#....#", "#....#", "######", "......"],
    "x": ["#....#", ".#..#.", "..##..", "..##..", ".#..#.", "#....#"],
}


def window(x, y, w, h, T, title, bar="bar", shadow=6, t=3):
    """A small retro OS window: hard shadow, title bar, three buttons."""
    out = [rect(x + shadow, y + shadow, w, h, T["shadow"],
                ' opacity="0.9"' if T["name"] == "light" else ' opacity="0.55"')]
    out.append(box(x, y, w, h, T["card"], T["line"], t))
    bh = 26
    out.append(rect(x + t, y + t, w - 2 * t, bh, T[bar]))
    out.append(rect(x + t, y + t + bh, w - 2 * t, t, T["line"]))
    out.append(ptext(title, x + 14, y + t + (bh - 14) / 2, 2, T["bartext"]))
    bx = x + w - t - 8 - 16
    for g in ("x", "max", "min"):
        out.append(box(bx, y + t + 5, 16, 16, T["btn"], T["bartext"], 2))
        cells = "".join(
            f"M{f(bx + 2 + c * 2)} {f(y + t + 7 + r * 2)}h2v2h-2z"
            for r, row in enumerate(BTN_GLYPHS[g]) for c, ch in enumerate(row) if ch == "#")
        out.append(f'<path fill="{T["bartext"]}" d="{cells}"/>')
        bx -= 22
    return "".join(out)


def chip(x, y, label, T, fill=None, s=2, pad=7):
    w = pf.width(label, s) + pad * 2
    h = 7 * s + pad * 2 - 2
    return box(x, y, w, h, fill or T["card2"], T["line"], 2) + \
        ptext(label, x + pad, y + pad - 1, s, T["text"]), w


def icon_tile(x, y, name, T, size=48, u=3, fill=None):
    pal = icon_palette(T)
    out = box(x, y, size, size, fill or T["card2"], T["line"], 2)
    off = (size - 12 * u) / 2
    out += pixels(S.ICONS[name], pal, x + off, y + off, u)
    return out


def doc(w, h, body, css="", title="", desc=""):
    motion = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">'
            f'<title id="t">{esc(title)}</title>'
            + (f"<desc>{esc(desc)}</desc>" if desc else "")
            + f'<style>{css}{motion}</style>'
            f'<g shape-rendering="crispEdges">{body}</g></svg>')


def write(name, T, svg):
    path = os.path.join(ASSETS, f"{name}-{T['name']}.svg")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg)


def cat_sit(x, y, u, prefix="cat", look=False):
    """Sitting cat with blink, ear twitch and a lazy tail. Returns (svg, css)."""
    out = [pixels(S.CAT_SIT, CAT, x, y, u)]
    tx, ty = S.TAIL_ORIGIN
    out.append(pixels(S.TAIL_UP, CAT, x + tx * u, y + ty * u, u, cls=f"{prefix}tA"))
    out.append(pixels(S.TAIL_RIGHT, CAT, x + tx * u, y + ty * u, u, cls=f"{prefix}tB"))
    out.append(pixels(S.TAIL_LEFT, CAT, x + tx * u, y + ty * u, u, cls=f"{prefix}tC"))
    out.append(overlay_only(S.EYES_CLOSED, CAT, x, y, u, f"{prefix}bl"))
    if look:
        out.append(overlay_only(S.EYES_LOOK_RIGHT, CAT, x, y, u, f"{prefix}lk"))
    out.append(overlay_only(S.EAR_TWITCH, CAT, x, y, u, f"{prefix}ear"))
    css = (frames_css(f"{prefix}tA", [(0, 30), (36, 55), (62, 72), (80, 100)], 7, True)
           + frames_css(f"{prefix}tB", [(55, 62), (72, 80)], 7, False)
           + frames_css(f"{prefix}tC", [(30, 36)], 7, False)
           + frames_css(f"{prefix}bl", [(40, 42), (88, 90)], 6.3, False)
           + frames_css(f"{prefix}ear", [(66, 69)], 9.1, False))
    if look:
        css += frames_css(f"{prefix}lk", [(20, 34)], 11, False)
    return "".join(out), css


# ==========================================================================
# HERO
# ==========================================================================
def computer(T, cxu, base, u):
    """Beige retro computer whose screen scrolls a packet list. -> (svg, css)"""
    cyu = base - 28 * u
    b = []

    def R(x0, y0, x1, y1, col):
        return rect(cxu + x0 * u, cyu + y0 * u, (x1 - x0) * u, (y1 - y0) * u, col)
    K, C1, C2 = "#262A56", "#FFF1D6", "#E9D2A8"
    b.append(R(0, 0, 28, 22, K) + R(1, 1, 27, 21, C1) + R(1, 18, 27, 21, C2))
    b.append(R(3, 3, 25, 17, K) + R(4, 4, 24, 16, T["screen"]))
    b.append(R(4, 19, 6, 20, T["pink"]) + R(7, 19, 9, 20, T["cyan"]) + R(22, 19, 24, 20, K))
    for i in range(3):
        b.append(R(26, 4 + i * 2, 27, 5 + i * 2, C2))
    b.append(R(10, 22, 18, 24, K) + R(11, 22, 17, 23, C2))
    b.append(R(1, 24, 27, 28, K) + R(2, 24, 26, 27, C1))
    for i in range(11):
        b.append(R(3 + i * 2, 25, 4 + i * 2, 26, C2))
    sx, sy, sw, sh = cxu + 4 * u, cyu + 4 * u, 20 * u, 12 * u
    P, C, Y = "#FF9CC8", "#8EDDF2", "#FFCB52"
    rows = [(9, C), (6, P), (11, C), (7, Y), (10, C), (5, P), (12, C), (8, C)]
    k = u / 5
    rh = 10 * k
    b.append(f'<clipPath id="scrc"><rect x="{f(sx)}" y="{f(sy)}" width="{f(sw)}" height="{f(sh)}"/></clipPath>'
             f'<g clip-path="url(#scrc)"><g class="scroll">')
    for rep in range(2):
        for i, (ln, col) in enumerate(rows):
            yy = sy + 6 * k + (rep * len(rows) + i) * rh
            b.append(rect(sx + 6 * k, yy, 18 * k, 4 * k, "#FFF1D6", ' opacity="0.55"'))
            b.append(rect(sx + 30 * k, yy, ln * 4 * k, 4 * k, col))
    b.append("</g>")
    b.append(rect(sx, sy + 6 * k + 3 * rh - 3 * k, sw, 10 * k, "#FFFFFF", ' opacity="0.13"'))
    b.append("</g>")
    css = (f".scroll{{animation:scroll 6.4s steps(8) infinite}}"
           f"@keyframes scroll{{from{{transform:translateY(0)}}to{{transform:translateY(-{f(len(rows) * rh)}px)}}}}")
    return "".join(b), css


def cat_on_books(T, bx, base, u):
    """Two sketchbooks (the illustrator's corner) with the cat sitting on them."""
    b = []
    by = base
    for dx, wu, hu, col in ((0, 22, 5, T["pink"]), (1, 20, 5, T["cyan"])):
        by -= hu * u
        b.append(box(bx + dx * u, by, wu * u, hu * u, col, "#262A56", 3 if u >= 5 else 2))
        b.append(rect(bx + dx * u + 3, by + hu * u - 8 * u / 5, wu * u - 6, 3 * u / 5, "#262A56", ' opacity="0.18"'))
        b.append(rect(bx + dx * u + wu * u - 16 * u / 5, by + 3, 4 * u / 5, hu * u - 6, "#FFF1D6"))
    svg, css = cat_sit(bx + 4, by - 23 * u + 3 * u / 5, u, "c", look=True)
    return "".join(b) + svg, css


def test_dialog(T, dx, dy, dw=164, dh=60):
    """Tiny floating test-runner window: progress fills, then PASS."""
    b, css = [], []
    b.append(rect(dx + 4, dy + 4, dw, dh, T["shadow"], ' opacity="0.5"'))
    b.append(box(dx, dy, dw, dh, T["card"], T["line"], 2))
    b.append(rect(dx + 2, dy + 2, dw - 4, 16, T["bar2"]))
    b.append(ptext("TEST.RUN", dx + 8, dy + 5, 1.5, T["bartext"]))
    b.append(box(dx + 10, dy + 26, dw - 62, 14, T["card2"], T["line"], 2))
    segs = 10
    seg_w = (dw - 62 - 8) / segs
    for i in range(segs):
        b.append(rect(dx + 14 + i * seg_w, dy + 30, seg_w - 2, 6, T["cyan2"], f' class="pg{i}"'))
        css.append(frames_css(f"pg{i}", [(int(5 + i * 6), 96)], 8, True))
    b.append(ptext("PASS", dx + dw - 44, dy + 29, 1.5, T["pink2"], extra=' class="pass"'))
    b.append(ptext("RUNNING", dx + 10, dy + 45, 1.2, T["muted"], extra=' class="run"'))
    b.append(ptext("ALL GREEN", dx + 10, dy + 45, 1.2, T["muted"], extra=' class="done"'))
    css.append(frames_css("pass", [(66, 96)], 8, True))
    css.append(frames_css("done", [(66, 96)], 8, True))
    css.append(frames_css("run", [(0, 66), (96, 100)], 8, False))
    return "".join(b), "".join(css)


def sky_and_floor(T, ix, iy, iw, ih, horizon, vx, fade_w):
    b = [f'<defs><linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="{T["skyA"]}"/><stop offset="1" stop-color="{T["skyB"]}"/>'
         f'</linearGradient><clipPath id="in"><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}"/></clipPath>'
         f'<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
         f'<stop offset="0" stop-color="{T["skyA"]}" stop-opacity="1"/>'
         f'<stop offset="0.7" stop-color="{T["skyA"]}" stop-opacity="0.85"/>'
         f'<stop offset="1" stop-color="{T["skyA"]}" stop-opacity="0"/></linearGradient></defs>',
         f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="url(#sky)"/>']
    fl = [f'<g clip-path="url(#in)" stroke="{T["grid"]}" stroke-width="2" opacity="{T["gridop"]}" '
          f'shape-rendering="geometricPrecision">']
    for i in range(-14, 15):
        fl.append(f'<line x1="{vx + i * 22}" y1="{horizon}" x2="{vx + i * 110}" y2="{iy + ih + 40}"/>')
    yy, step = horizon, 6
    while yy < iy + ih:
        fl.append(f'<line x1="{ix}" y1="{f(yy)}" x2="{ix + iw}" y2="{f(yy)}"/>')
        step *= 1.45
        yy += step
    fl.append("</g>")
    b.append("".join(fl))
    if fade_w:
        b.append(f'<rect x="{ix}" y="{horizon}" width="{fade_w}" height="{iy + ih - horizon}" fill="url(#fade)"/>')
    return "".join(b)


def name_block(T, nx, ny, s, gap, css):
    """HELLO line, RITUL / ARYA with a chromatic offset, cursor, ink marks."""
    b = [ptext("HELLO, WORLD! I'M", nx + 2, ny - 30, 2, T["pink2"])]
    for i, word in enumerate(("RITUL", "ARYA")):
        yy = ny + i * (7 * s + gap)
        b.append(ptext(word, nx + s * 2 / 3, yy + s * 2 / 3, s, T["name3"]))
        b.append(ptext(word, nx + s / 3, yy + s / 3, s, T["name2"]))
        b.append(ptext(word, nx, yy, s, T["name1"]))
    cx = nx + pf.width("ARYA", s) + 12
    cy = ny + (7 * s + gap)
    b.append(rect(cx, cy + 6 * s, 5 * s - 4, s, T["pink2"], ' class="cur"'))
    css.append(frames_css("cur", [(0, 50)], 1.1, True))
    b.append(hand_marks(nx + pf.width("RITUL", s) + 18, ny + 10, T["pink2"], scale=s / 9 + 0.12))
    return "".join(b)


def descriptor_block(T, x, y):
    """'RESEARCH AND DEVELOPMENT' plus the descriptor chips. Returns bottom y."""
    b = [ptext(CONTENT["designation"], x, y, 2, T["text"])]
    yy = y + 26
    for labels in CONTENT["descriptors"]:
        cx = x
        for label in labels:
            svg, w = chip(cx, yy, label, T, fill=T["card"])
            b.append(svg)
            cx += w + 10
        yy += 34
    return "".join(b)


HERO_DESC = ("A retro desktop window: RITUL ARYA in pixel letters, Research and Development; "
             "software engineer, RDMA protocols, illustrator. A pixel-art orange cat sits on two "
             "sketchbooks beside an old computer that scrolls a packet capture.")


def build_hero(T):
    W, H = 840, 336
    wx, wy, ww, wh, t = 6, 6, 822, 318, 3
    ix, iy = wx + t, wy + t + 26 + t
    iw, ih = ww - 2 * t, wh - 2 * t - 26 - t
    css = [SPARKLE_CSS, BOIL_CSS]
    b = [window(wx, wy, ww, wh, T, "RITUL.OS  ~/HOME")]
    b.append(sky_and_floor(T, ix, iy, iw, ih, 244, 660, 470))
    b.append(name_block(T, 46, 86, 7, 20, css))
    b.append(descriptor_block(T, 46, 228))
    u, base = 4, 300
    for fn in (lambda: computer(T, 500, base, u), lambda: cat_on_books(T, 652, base, u),
               lambda: test_dialog(T, 590, 64)):
        svg, c = fn()
        b.append(svg)
        css.append(c)
    for (sx_, sy_, u_, col, d, dur) in (
        (790, 160, 4, T["pink2"], 0.0, 3.4), (470, 130, 3, T["cyan2"], 1.2, 2.9),
        (356, 66, 4, T["cyan2"], 2.2, 3.8), (632, 166, 3, T["yellow"], 0.6, 3.1),
        (424, 236, 3, T["pink2"], 1.7, 3.6), (800, 266, 3, T["cyan2"], 2.6, 4.1),
    ):
        b.append(sparkle(sx_, sy_, u_, col, d, dur))
    write("hero", T, doc(W, H, "".join(b), "".join(css), "Ritul Arya, Research and Development", HERO_DESC))


def build_hero_mobile(T):
    """Portrait hero for narrow screens (served via a max-width <source>)."""
    W, H = 400, 482
    wx, wy, ww, wh, t = 4, 4, 386, 470, 3
    ix, iy = wx + t, wy + t + 26 + t
    iw, ih = ww - 2 * t, wh - 2 * t - 26 - t
    css = [SPARKLE_CSS, BOIL_CSS]
    b = [window(wx, wy, ww, wh, T, "RITUL.OS", shadow=6)]
    b.append(sky_and_floor(T, ix, iy, iw, ih, 372, 200, 0))
    b.append(name_block(T, 28, 82, 8, 18, css))
    b.append(descriptor_block(T, 28, 232))
    u, base = 4, 460
    for fn in (lambda: computer(T, 34, base, u), lambda: cat_on_books(T, 206, base, u)):
        svg, c = fn()
        b.append(svg)
        css.append(c)
    for (sx_, sy_, u_, col, d, dur) in (
        (350, 74, 4, T["cyan2"], 2.2, 3.8), (366, 330, 3, T["pink2"], 0.0, 3.4),
        (176, 326, 3, T["yellow"], 0.6, 3.1), (330, 170, 3, T["pink2"], 1.7, 3.6),
    ):
        b.append(sparkle(sx_, sy_, u_, col, d, dur))
    write("hero-mobile", T, doc(W, H, "".join(b), "".join(css), "Ritul Arya, Research and Development", HERO_DESC))


# ==========================================================================
# EXPERIENCE + STACK: two columns, each one image with its own heading
# ==========================================================================
COL_W = 400
EXP_BOX_H = 176
COL_H = 84 + EXP_BOX_H * 2 + 22 + 14


def col_label(T, num, title, x0=8, y0=16):
    """Left-aligned section heading: number badge, pixel title, ink marks."""
    s, badge = 3, 40
    tw = pf.width(title, s)
    b = [rect(x0 + 4, y0 + 4, badge, badge, T["shadow"], ' opacity="0.8"' if T["name"] == "light" else ' opacity="0.5"'),
         box(x0, y0, badge, badge, T["bar"], T["line"], 3),
         ptext(num, x0 + badge / 2, y0 + (badge - 14) / 2, 2, T["bartext"], anchor="middle")]
    tx = x0 + badge + 16
    b.append(ptext(title, tx, y0 + 4, s, T["text"]))
    b.append(squiggle(tx, y0 + 36, tw, T["pink2"]))
    b.append(hand_marks(tx + tw + 14, y0 + 6, T["cyan2"], rot=8, scale=0.82))
    b.append(sparkle(tx + tw + 62, y0 + 20, 3, T["yellow"], 0.4 * len(title) % 3, 3.6, big=3))
    return "".join(b)


DIAMOND = [".x.", "xxx", ".x."]


def bullet(x, y, color, u=2):
    cells = "".join(f"M{f(x + c * u)} {f(y + r * u)}h{f(u)}v{f(u)}h-{f(u)}z"
                    for r, row in enumerate(DIAMOND) for c, ch in enumerate(row) if ch == "x")
    return f'<path fill="{color}" d="{cells}"/>'


def build_experience_column(T):
    W, H = COL_W, COL_H
    b = [col_label(T, "01", "EXPERIENCE")]
    y = 84
    for i, e in enumerate(CONTENT["experience"]):
        b.append(window(4, y, W - 14, EXP_BOX_H, T, e["bar"], bar="bar" if i == 0 else "bar2"))
        x = 24
        b.append(text(x, y + 60, e["role"], 17, T["text"], weight=700))
        b.append(bullet(x + 1, y + 74, T["pink2"]))
        b.append(text(x + 16, y + 83, e["org"], 13.5, T["muted"]))
        b.append(bullet(x + 1, y + 94, T["cyan2"]))
        b.append(text(x + 16, y + 103, e["when"], 13.5, T["muted"]))
        b.append(rect(x, y + 115, W - 14 - 40, 2, T["line"], ' opacity="0.18"'))
        for j, ln in enumerate(e["lines"]):
            b.append(text(x, y + 138 + j * 20, ln, 14, T["text"]))
        y += EXP_BOX_H + 22
    b.append(sparkle(W - 40, 84 + 62, 3, T["pink2"], 0.8, 3.3, big=3))
    b.append(sparkle(W - 52, 84 + EXP_BOX_H + 22 + 64, 2, T["cyan2"], 1.9, 3.0, big=3))
    desc = " ".join(f'{e["role"]}, {e["org"]}, {e["when"]}. {" ".join(e["lines"])}'
                    for e in CONTENT["experience"])
    write("col-experience", T, doc(W, H, "".join(b), SPARKLE_CSS + BOIL_CSS, "Experience", desc))


def build_stack_column(T):
    W, H = COL_W, COL_H
    b = [col_label(T, "02", "STACK")]
    wy = 84
    wh = H - wy - 14
    b.append(window(4, wy, W - 14, wh, T, "TOOLBOX/"))
    x = 22
    groups = [
        ("I WRITE", [("c", "C"), ("bash", "bash")], "ON", [("linux", "linux"), ("docker", "docker")]),
        ("I DEBUG WITH", [("gdb", "gdb"), ("wireshark", "wireshark"), ("tcpdump", "tcpdump"),
                          ("ixanvl", "IxANVL"), ("pytest", "pytest")], None, None),
        ("I SHIP WITH", [("git", "git"), ("make", "make"), ("jira", "jira")], None, None),
    ]
    cell = 70
    yy = wy + 50
    for label, items, label2, items2 in groups:
        b.append(ptext(label, x, yy, 2, T["pink2"]))
        if label2:
            b.append(ptext(label2, x + cell * 2 + 34, yy, 2, T["pink2"]))
        ty = yy + 22
        for i, (ic, cap) in enumerate(items):
            cx = x + i * cell
            b.append(icon_tile(cx + 7, ty, ic, T, 48, 3))
            b.append(text(cx + 31, ty + 66, cap, 11.5, T["muted"], family=MONO, anchor="middle"))
        for i, (ic, cap) in enumerate(items2 or []):
            cx = x + cell * 2 + 34 + i * cell
            b.append(icon_tile(cx + 7, ty, ic, T, 48, 3))
            b.append(text(cx + 31, ty + 66, cap, 11.5, T["muted"], family=MONO, anchor="middle"))
        yy += 112
    b.append(f'<path d="M{x + cell * 2 + 18} {wy + 54} Q{x + cell * 2 + 15} {wy + 98} {x + cell * 2 + 19} {wy + 138}" '
             f'stroke="{T["line"]}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round" fill="none" opacity="0.6"/>')
    b.append(sparkle(W - 46, H - 70, 3, T["yellow"], 1.1, 3.5, big=3))
    b.append(sparkle(W - 74, H - 46, 2, T["cyan2"], 2.0, 3.0, big=3))
    write("col-stack", T, doc(W, H, "".join(b), SPARKLE_CSS + BOIL_CSS, "Stack",
                              "Toolbox. I write C and Bash, on Linux and Docker. I debug with gdb, Wireshark, "
                              "tcpdump, IxANVL and pytest. I ship with git, make and Jira."))


# ==========================================================================
# QUOTE
# ==========================================================================
def build_quote(T, mobile=False):
    import textwrap
    if mobile:
        W, wrap, size, lead, u, qu = 400, 28, 18, 26, 3, 4
        wx, ww = 4, 386
    else:
        W, wrap, size, lead, u, qu = 840, 50, 21, 30, 4, 5
        wx, ww = 46, 744
    lines = textwrap.wrap(CONTENT["quote"], wrap)
    wy = 16 * u
    body_h = 26 + 34 + len(lines) * lead + 26 + 30
    H = wy + body_h + 12
    b = [window(wx, wy, ww, body_h, T, "QUOTE.TXT", bar="bar2", shadow=6)]
    qp = {"k": T["pink2"]}
    b.append(pixels([r[::-1] for r in S.QUOTE_MARK[::-1]], qp, wx + 24, wy + 44, qu))
    b.append(pixels(S.QUOTE_MARK, qp, wx + ww - 24 - 7 * qu, wy + body_h - 22 - 5 * qu, qu))
    cx = wx + ww / 2
    cy = wy + 26 + 34 + size * 0.75
    for i, ln in enumerate(lines):
        b.append(text(cx, cy + i * lead, ln, size, T["text"], family=SERIF, italic=True, anchor="middle"))
    b.append(text(cx, cy + len(lines) * lead + 6, CONTENT["quote_by"], 12.5 if mobile else 13,
                  T["muted"], family=MONO, anchor="middle"))
    # the cat, loafing on the window, tail hanging over the edge
    lx = wx + ww - 34 * u - (90 if mobile else 130)
    ly = wy - 14 * u + 1
    b.append(pixels(S.CAT_LOAF, CAT, lx, ly, u))
    ox, oy = S.TAIL_HANG_ORIGIN
    b.append(pixels(S.TAIL_HANG_A, CAT, lx + ox * u, ly + oy * u, u, cls="hA"))
    b.append(pixels(S.TAIL_HANG_B, CAT, lx + ox * u, ly + oy * u, u, cls="hB"))
    css = [SPARKLE_CSS,
           frames_css("hA", [(0, 25), (50, 75)], 2.8, True),
           frames_css("hB", [(25, 50), (75, 100)], 2.8, False)]
    for i, (zx, zy, d) in enumerate(((lx - 2 * u, ly + u, 0), (lx - 6 * u, ly - 2.5 * u, 1.2))):
        b.append(f'<g class="zz" style="animation-delay:-{d}s">'
                 f'{ptext("Z", zx, zy, (2 + i * 0.5) * u / 4, T["cyan2"])}</g>')
    css.append(".zz{animation:zz 2.4s steps(4) infinite}"
               "@keyframes zz{0%{opacity:0;transform:translate(0,4px)}25%{opacity:1}"
               "100%{opacity:0;transform:translate(-6px,-14px)}}")
    spark = (((140, 40, 3, T["yellow"], 0.2, 3.7), (320, 26, 2, T["cyan2"], 1.3, 3.0),
              (770, 30, 3, T["pink2"], 2.0, 3.4)) if not mobile else
             ((40, 30, 3, T["yellow"], 0.2, 3.7), (140, 20, 2, T["cyan2"], 1.3, 3.0)))
    for (sx_, sy_, u_, col, d, dur) in spark:
        b.append(sparkle(sx_, sy_, u_, col, d, dur, big=3 if u_ < 3 else 4))
    svg = doc(W, H, "".join(b), "".join(css), "A favourite quote",
              CONTENT["quote"] + " " + CONTENT["quote_by"])
    write("quote-mobile" if mobile else "quote", T, svg)


# ==========================================================================
# FOOTER, BUTTON, PET
# ==========================================================================
def build_footer(T, mobile=False):
    W, H = (400, 176) if mobile else (840, 132)
    b = []
    css = [SPARKLE_CSS]
    cy = H - 22
    # a simple separator the cushion rests on
    b.append(rect(0, cy, W, 2, T["line"], ' opacity="0.45"'))
    u = 3 if mobile else 4
    px = 26 if mobile else 120
    py = cy - 14
    b.append(box(px - 10, py, 28 * u + 20, 14, T["pink"], T["line"], 2))
    sx, sy = px, py - 13 * u + 4
    b.append(pixels(S.CAT_SLEEP, CAT, sx, sy, u))
    for (zx, zy, d, s) in ((sx + 20, sy - 14, 0, 2), (sx + 4, sy - 32, 0.8, 2.5), (sx - 10, sy - 52, 1.6, 3)):
        b.append(f'<g class="zz" style="animation-delay:-{d}s">{ptext("Z", zx, zy, s, T["cyan2"])}</g>')
    css.append(".zz{animation:zz 2.4s steps(4) infinite}"
               "@keyframes zz{0%{opacity:0;transform:translate(0,6px)}30%{opacity:1}"
               "100%{opacity:0;transform:translate(-6px,-12px)}}")
    s = 2.5
    if mobile:
        tx = 150
        for i, ln in enumerate(("THANKS FOR", "STOPPING BY!")):
            b.append(ptext(ln, tx, 30 + i * 28, s, T["text"]))
        tw = pf.width("STOPPING BY!", s)
        b.append(squiggle(tx, 30 + 28 + 26, tw, T["pink2"], 2.6))
        b.append(text(tx, 108, "packet cat is on night shift.", 11.5, T["muted"], family=MONO))
        b.append(sparkle(tx + tw + 16, 28, 3, T["pink2"], 1.6, 3.2, big=3))
    else:
        tx = 330
        msg = "THANKS FOR STOPPING BY!"
        tw = pf.width(msg, s)
        b.append(ptext(msg, tx, 34, s, T["text"]))
        b.append(squiggle(tx, 62, tw, T["pink2"], 2.6))
        b.append(text(tx, 84, "packet cat is on night shift.", 12, T["muted"], family=MONO))
        b.append(sparkle(tx - 22, 40, 3, T["yellow"], 0.4, 3.6, big=3))
        b.append(sparkle(tx + tw + 26, 30, 3, T["pink2"], 1.6, 3.2, big=3))
    svg = doc(W, H, "".join(b), "".join(css), "Thanks for stopping by!",
              "Packet the pixel cat asleep on a cushion. Packet cat is on night shift.")
    write("footer-mobile" if mobile else "footer", T, svg)


def build_button(T, slug, label, fill="bar"):
    s = 1.5
    tw = pf.width(label, s)
    W, H = tw + 28 + 5, 34
    b = [rect(5, 5, W - 5, H - 5, T["shadow"], ' opacity="0.9"' if T["name"] == "light" else ' opacity="0.55"'),
         box(0, 0, W - 5, H - 5, T[fill], T["line"], 2),
         ptext(label, 14, (H - 5 - 7 * s) / 2, s, T["bartext"])]
    write(f"btn-{slug}", T, doc(W, H, "".join(b), "", label.title()))


def pet_frame(T, title, bar):
    W, H = 340, 172
    return W, H, [window(4, 4, W - 13, H - 13, T, title, bar=bar, shadow=5)]


def build_pet_idle(T):
    """Default: Packet looks straight at you. Neutral, no hearts. (<summary>)"""
    W, H, b = pet_frame(T, "PACKET.EXE", "bar2")
    u = 4
    cx, cy = 30, H - 13 - 3 - 23 * u - 8
    b.append(pixels(S.CAT_SIT, CAT, cx, cy, u))
    tx, ty = S.TAIL_ORIGIN
    b.append(pixels(S.TAIL_UP, CAT, cx + tx * u, cy + ty * u, u, cls="tA"))
    b.append(pixels(S.TAIL_RIGHT, CAT, cx + tx * u, cy + ty * u, u, cls="tB"))
    css = [frames_css("tA", [(0, 70), (85, 100)], 6, True), frames_css("tB", [(70, 85)], 6, False)]
    b.append(ptext("PET ME?", 172, 70, 2.5, T["text"]))
    b.append(text(172, 108, "click Packet ▸", 12, T["muted"], family=MONO))
    b.append(sparkle(300, 58, 2, T["cyan2"], 0.6, 3.4, big=3))
    write("pet-idle", T, doc(W, H, "".join(b), "".join(css) + SPARKLE_CSS, "Pet Packet",
                             "Packet the cat sits looking straight at you. Click to pet."))


def build_pet_happy(T):
    """After the click: eyes closed, hearts all around. (<details> body)"""
    W, H, b = pet_frame(T, "PURR.EXE", "bar")
    u = 4
    cx, cy = 30, H - 13 - 3 - 23 * u - 8
    b.append(pixels(S.CAT_SIT, CAT, cx, cy, u, overlays=S.EYES_HAPPY,
                    extra=(S.TAIL_RIGHT, S.TAIL_ORIGIN)))
    css = [".ht{animation:ht 2.6s steps(8) infinite;opacity:0}"
           "@keyframes ht{0%{opacity:0;transform:translate(0,8px)}20%{opacity:1}"
           "75%{opacity:1}100%{opacity:0;transform:translate(0,-22px)}}"]
    hp = {"k": "#262A56", "p": "#FF9CC8", "w": "#FFFFFF"}
    for (hx, hy, d) in ((cx - 8, cy + 24, 0), (cx + 70, cy + 6, 0.65), (cx + 32, cy - 10, 1.3),
                        (cx + 94, cy + 44, 1.95)):
        b.append(f'<g class="ht" style="animation-delay:-{d}s">{pixels(S.HEART, hp, hx, hy, 3)}</g>')
    b.append(ptext("PRRRR...", 172, 70, 2.5, T["text"]))
    b.append(ptext("♥ ACK ♥", 172, 100, 2.5, T["pink2"]))
    write("pet-happy", T, doc(W, H, "".join(b), "".join(css), "Packet purrs",
                              "Packet closes its eyes and purrs, with hearts floating around."))


# ==========================================================================
# AVATAR
# ==========================================================================
AVATAR_BG = "#FFC2DC"
AVATAR_N = 28


def avatar_grid():
    """28x28 grid: Packet's head and chest, centred, on pink with two sparkles."""
    N = AVATAR_N
    g = [["B"] * N for _ in range(N)]
    ox, oy = 5, 5
    rows = S.CAT_SIT[:17] + [S.CAT_SIT[16]] * (N - oy - 17)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row[:18]):
            if ch != "." and oy + y < N:
                g[oy + y][ox + x] = ch
    for (sx, sy, col) in ((3, 12, "S"), (24, 8, "C")):
        for (dx, dy) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            g[sy + dy][sx + dx] = col
    g[4][21] = "S"
    g[20][25] = "S"
    return ["".join(r) for r in g]


AVATAR_PAL = dict(CAT, B=AVATAR_BG, S="#FFFFFF", C="#62CDEB")


def build_avatar_svg():
    grid = avatar_grid()
    u = 18
    n = len(grid) * u
    body = pixels(grid, AVATAR_PAL, 0, 0, u)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n}" height="{n}" viewBox="0 0 {n} {n}">'
           f'<g shape-rendering="crispEdges">{body}</g></svg>')
    with open(os.path.join(ASSETS, "avatar.svg"), "w") as fh:
        fh.write(svg)


def build_avatar_png():
    from PIL import Image
    grid = avatar_grid()
    n = len(grid)
    img = Image.new("RGB", (n, n))
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            hexc = AVATAR_PAL[ch].lstrip("#")
            img.putpixel((x, y), tuple(int(hexc[i:i + 2], 16) for i in (0, 2, 4)))
    img.resize((n * 18, n * 18), Image.NEAREST).save(os.path.join(ASSETS, "avatar.png"), optimize=True)


# ==========================================================================
def main():
    os.makedirs(ASSETS, exist_ok=True)
    # start clean, but keep the stats cards (they belong to repo_stats.py)
    for name in os.listdir(ASSETS):
        if name.endswith(".svg") and not name.startswith("stats"):
            os.remove(os.path.join(ASSETS, name))
    for T in THEMES:
        build_hero(T)
        build_hero_mobile(T)
        build_experience_column(T)
        build_stack_column(T)
        build_quote(T)
        build_quote(T, mobile=True)
        build_button(T, "linkedin", "LINKEDIN ↗")
        build_pet_idle(T)
        build_pet_happy(T)
        build_footer(T)
        build_footer(T, mobile=True)
    build_avatar_svg()
    if "--avatar" in sys.argv:
        build_avatar_png()
    print("built", len(os.listdir(ASSETS)), "files in", os.path.normpath(ASSETS))


if __name__ == "__main__":
    main()
