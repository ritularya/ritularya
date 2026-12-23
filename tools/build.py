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
    "experience": [
        {
            "file": "exp-keysight-engineer",
            "bar": "EXPERIENCE.LOG",
            "role": "R&D Engineer 1, Software",
            "org": "Keysight Technologies · Kolkata",
            "when": "AUG 2025 → NOW",
            "lines": [
                "Writing C conformance tests for Meta-RoCE,",
                "Meta's RDMA transport for AI accelerators.",
            ],
            "points": [
                ("65+", "test variants, shipped in staged releases"),
                ("★", "Keysight division excellence award (team)"),
            ],
            "icon": "packet",
        },
        {
            "file": "exp-keysight-intern",
            "bar": "EXPERIENCE.LOG",
            "role": "R&D Intern",
            "org": "Keysight Technologies · Kolkata",
            "when": "JUL 2024 → JUL 2025",
            "lines": [
                "Helped move Soft-RoCE (RoCEv2) out of the",
                "kernel and into multithreaded user space.",
            ],
            "points": [
                ("✓", "virtual RDMA device discovery"),
                ("5/20", "interns picked to demo to leadership"),
            ],
            "icon": "nic",
        },
    ],
    "projects": [
        {
            "file": "proj-meta-roce",
            "bar": "CONFORMANCE/",
            "name": "Meta-RoCE conformance",
            "kind": "work · C · IxANVL",
            "lines": [
                "Test variants for reliability, sequence",
                "numbering, congestion control and packet",
                "formats — debugged one pcap at a time.",
            ],
            "tags": ["C", "IXANVL", "PCAP", "GDB"],
            "note": "closed source · shipped to Meta",
            "icon": "ixanvl",
        },
        {
            "file": "proj-soft-roce",
            "bar": "SOFT-ROCE/",
            "name": "Soft-RoCE, in user space",
            "kind": "internship · C · Linux RDMA",
            "lines": [
                "A RoCEv2 HCA that skips the kernel's",
                "InfiniBand core: memory ops, timers and",
                "packet I/O, all in user space.",
            ],
            "tags": ["C", "RDMA", "LINUX", "PYTEST"],
            "note": "published · IPCOM000277628D",
            "icon": "nic",
        },
    ],
}

# ==========================================================================
# THEMES
# ==========================================================================
LIGHT = dict(
    name="light",
    card="#FFFBF3", card2="#FFF1E0", line="#262A56", text="#262A56",
    muted="#5D618F", pink="#FF9CC8", pink2="#E2559A", cyan="#9BE0F6",
    cyan2="#1F94BF", lilac="#CBBDFF", yellow="#FFCB52", shadow="#262A56",
    bar="#FFADD1", bar2="#A8E5F8", bartext="#262A56", btn="#FFFBF3",
    skyA="#FFE6F1", skyB="#E2F3FF", grid="#F4A7C9", gridop="0.55",
    name1="#262A56", name2="#FF8CC0", name3="#7FD6F2",
    l_eth="#FFF1E0", l_ip="#D9F3FC", l_udp="#E7E0FF", l_bth="#FFD9EA",
    l_data="#FFF6D8", l_icrc="#EFEFF7", screen="#20244F", mtn="#C7D9F5",
    mtnsnow="#FFFFFF",
)
DARK = dict(
    name="dark",
    card="#15183A", card2="#1E2250", line="#9AA2FF", text="#F5F0FF",
    muted="#AEB3E0", pink="#FF7AB8", pink2="#FF8CC6", cyan="#6FE3F7",
    cyan2="#7DE9FB", lilac="#A796FF", yellow="#FFD36B", shadow="#FF7AB8",
    bar="#FF7AB8", bar2="#6FE3F7", bartext="#14162E", btn="#FFE3F0",
    skyA="#251C55", skyB="#0E2546", grid="#FF7AB8", gridop="0.35",
    name1="#FFF4E6", name2="#FF5FA8", name3="#3FCDEB",
    l_eth="#262A5C", l_ip="#173A5C", l_udp="#2E2766", l_bth="#4A1E4F",
    l_data="#2F2B45", l_icrc="#1E2147", screen="#0B0D24", mtn="#2D3470",
    mtnsnow="#E9E6FF",
)
THEMES = (LIGHT, DARK)

CAT = {"k": "#262A56", "o": "#F29B4B", "d": "#D9722F", "w": "#FFF7EE",
       "p": "#FF8DBF", "b": "#FFB3D1", "l": "#F8C08A", "c": "#62CDEB", "y": "#FFCB52"}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',Palatino,'Times New Roman',serif"


def icon_palette(T):
    return {"k": T["line"] if T["name"] == "dark" else "#262A56",
            "c": "#9BE0F6", "w": "#FFFDF8", "p": "#FF9CC8", "y": "#FFCB52",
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
    b.append(R(4, 19, 6, 20, "#FF8DBF") + R(7, 19, 9, 20, "#7FD6F2") + R(22, 19, 24, 20, K))
    for i in range(3):
        b.append(R(26, 4 + i * 2, 27, 5 + i * 2, C2))
    b.append(R(10, 22, 18, 24, K) + R(11, 22, 17, 23, C2))
    b.append(R(1, 24, 27, 28, K) + R(2, 24, 26, 27, C1))
    for i in range(11):
        b.append(R(3 + i * 2, 25, 4 + i * 2, 26, C2))
    # screen: a packet list scrolling like a capture, one row at a time
    sx, sy, sw, sh = cxu + 4 * u, cyu + 4 * u, 20 * u, 12 * u
    rows = [(9, "#7FD6F2"), (6, "#FF8DBF"), (11, "#7FD6F2"), (7, "#FFCB52"),
            (10, "#7FD6F2"), (5, "#FF8DBF"), (12, "#7FD6F2"), (8, "#7FD6F2")]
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


def test_dialog(T, dx, dy, dw=176, dh=64):
    """Tiny floating test-runner window: progress fills, then PASS."""
    b, css = [], []
    b.append(rect(dx + 4, dy + 4, dw, dh, T["shadow"], ' opacity="0.5"'))
    b.append(box(dx, dy, dw, dh, T["card"], T["line"], 2))
    b.append(rect(dx + 2, dy + 2, dw - 4, 16, T["bar2"]))
    b.append(ptext("TEST.RUN", dx + 8, dy + 5, 1.5, T["bartext"] if T["name"] == "dark" else T["text"]))
    b.append(box(dx + 10, dy + 28, dw - 64, 14, T["card2"], T["line"], 2))
    segs = 10
    seg_w = (dw - 64 - 8) / segs
    for i in range(segs):
        b.append(rect(dx + 14 + i * seg_w, dy + 32, seg_w - 2, 6, T["cyan2"], f' class="pg{i}"'))
        css.append(frames_css(f"pg{i}", [(int(5 + i * 6), 96)], 8, True))
    b.append(ptext("PASS", dx + dw - 46, dy + 31, 1.5, T["pink2"], extra=' class="pass"'))
    b.append(ptext("RUNNING", dx + 10, dy + 47, 1.2, T["muted"], extra=' class="run"'))
    b.append(ptext("ALL GREEN", dx + 10, dy + 47, 1.2, T["muted"], extra=' class="done"'))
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


def name_block(T, nx, ny, s, css):
    b = [ptext("HELLO, WORLD! I'M", nx + 2, ny - 28, 2, T["pink2"])]
    for i, word in enumerate(("RITUL", "ARYA")):
        yy = ny + i * (7 * s + 16)
        b.append(ptext(word, nx + s * 2 / 3, yy + s * 2 / 3, s, T["name3"]))
        b.append(ptext(word, nx + s / 3, yy + s / 3, s, T["name2"]))
        b.append(ptext(word, nx, yy, s, T["name1"]))
    cx = nx + pf.width("ARYA", s) + 14
    cy = ny + (7 * s + 16)
    b.append(rect(cx, cy + 6 * s, 5 * s - 6, s, T["pink2"], ' class="cur"'))
    css.append(frames_css("cur", [(0, 50)], 1.1, True))
    b.append(hand_marks(nx + pf.width("RITUL", s) + 22, ny + 14, T["pink2"]))
    return "".join(b)


HERO_DESC = ("A retro desktop window: the name RITUL ARYA in pixel letters, and a pixel-art "
             "orange cat sitting on two sketchbooks beside an old computer that scrolls a packet capture.")


def build_hero(T):
    W, H = 840, 336
    wx, wy, ww, wh, t = 6, 6, 822, 318, 3
    ix, iy = wx + t, wy + t + 26 + t
    iw, ih = ww - 2 * t, wh - 2 * t - 26 - t
    css = [SPARKLE_CSS, BOIL_CSS]
    b = [window(wx, wy, ww, wh, T, "RITUL.OS  ~/HOME")]
    b.append(sky_and_floor(T, ix, iy, iw, ih, 240, 660, 480))
    b.append(name_block(T, 46, 86, 9, css))
    for row, labels in enumerate((("SOFTWARE ENGINEER",), ("RDMA & PROTOCOLS", "ILLUSTRATOR"))):
        cx, cy = 46, 246 + row * 36
        for label in labels:
            svg, w = chip(cx, cy, label, T, fill=T["card"])
            b.append(svg)
            cx += w + 10
    u, base = 5, 292
    for fn in (lambda: computer(T, 494, base, u), lambda: cat_on_books(T, 656, base, u),
               lambda: test_dialog(T, 586, 52)):
        svg, c = fn()
        b.append(svg)
        css.append(c)
    for (sx_, sy_, u_, col, d, dur) in (
        (800, 150, 4, T["pink2"], 0.0, 3.4), (470, 112, 3, T["cyan2"], 1.2, 2.9),
        (402, 64, 4, T["cyan2"], 2.2, 3.8), (642, 140, 3, T["yellow"], 0.6, 3.1),
        (404, 232, 3, T["pink2"], 1.7, 3.6), (806, 262, 3, T["cyan2"], 2.6, 4.1),
    ):
        b.append(sparkle(sx_, sy_, u_, col, d, dur))
    write("hero", T, doc(W, H, "".join(b), "".join(css), "Ritul Arya, software engineer", HERO_DESC))


def build_hero_mobile(T):
    """Portrait hero for narrow screens (served via a max-width <source>)."""
    W, H = 400, 452
    wx, wy, ww, wh, t = 4, 4, 386, 440, 3
    ix, iy = wx + t, wy + t + 26 + t
    iw, ih = ww - 2 * t, wh - 2 * t - 26 - t
    css = [SPARKLE_CSS, BOIL_CSS]
    b = [window(wx, wy, ww, wh, T, "RITUL.OS", shadow=6)]
    b.append(sky_and_floor(T, ix, iy, iw, ih, 330, 200, 0))
    b.append(name_block(T, 28, 82, 9, css))
    b.append(text(30, 262, "software engineer · RDMA · illustrator", 14, T["pink2"], family=MONO))
    u, base = 4, 422
    for fn in (lambda: computer(T, 34, base, u), lambda: cat_on_books(T, 196, base, u)):
        svg, c = fn()
        b.append(svg)
        css.append(c)
    for (sx_, sy_, u_, col, d, dur) in (
        (350, 70, 4, T["cyan2"], 2.2, 3.8), (360, 300, 3, T["pink2"], 0.0, 3.4),
        (168, 290, 3, T["yellow"], 0.6, 3.1), (330, 190, 3, T["pink2"], 1.7, 3.6),
    ):
        b.append(sparkle(sx_, sy_, u_, col, d, dur))
    write("hero-mobile", T, doc(W, H, "".join(b), "".join(css), "Ritul Arya, software engineer", HERO_DESC))


# ==========================================================================
# SECTION LABELS
# ==========================================================================
def build_label(T, slug, num, title, icon):
    s = 3
    tw = pf.width(title, s)
    badge = 40
    total = badge + 16 + tw + 44
    W, H = max(420, total + 40), 72
    x0 = (W - total) / 2
    b = []
    b.append(rect(x0 + 4, 18 + 4, badge, badge, T["shadow"], ' opacity="0.8"' if T["name"] == "light" else ' opacity="0.5"'))
    b.append(box(x0, 18, badge, badge, T["bar"], T["line"], 3))
    b.append(ptext(num, x0 + badge / 2, 18 + (badge - 14) / 2, 2, T["bartext"], anchor="middle"))
    tx = x0 + badge + 16
    b.append(ptext(title, tx, 22, s, T["text"]))
    b.append(squiggle(tx, 54, tw, T["pink2"]))
    b.append(hand_marks(tx + tw + 14, 24, T["cyan2"], rot=8, scale=0.82))
    b.append(sparkle(x0 - 16, 30, 3, T["yellow"], 0.4 * len(title) % 3, 3.6, big=3))
    svg = doc(W, H, "".join(b), SPARKLE_CSS + BOIL_CSS, title.title())
    write(f"label-{slug}", T, svg)


# ==========================================================================
# EXPERIENCE CARDS
# ==========================================================================
CARD_W = 400


def build_experience(T, e):
    W, H = CARD_W, 252
    b = [window(4, 4, W - 14, H - 14, T, e["bar"])]
    x = 22
    b.append(icon_tile(x, 46, e["icon"], T, 52, 3))
    b.append(text(x + 66, 66, e["role"], 18, T["text"], weight=700))
    b.append(text(x + 66, 88, e["org"], 13.5, T["muted"]))
    # dates
    c, w = chip(x, 110, e["when"], T, fill=T["card"])
    b.append(c)
    yy = 158
    for ln in e["lines"]:
        b.append(text(x, yy, ln, 14.5, T["text"]))
        yy += 21
    yy += 8
    for mark, label in e["points"]:
        if mark == "★":
            b.append(sparkle(x + 9, yy - 5, 2.5, T["pink2"], 0.5, 3.3, big=3))
        elif mark == "✓":
            b.append(ptext("✓", x + 3, yy - 11, 2, T["cyan2"]))
        else:
            b.append(ptext(mark, x, yy - 11, 2, T["pink2"]))
        b.append(text(x + 62, yy, label, 13.5, T["muted"]))
        yy += 22
    if e["points"] and e["points"][0][0] == "65+":
        b.append(hand_circle(x + 18, yy - 2 * 22 - 4, 28, 13, T["cyan2"]))
    svg = doc(W, H, "".join(b), SPARKLE_CSS, f'{e["role"]} at {e["org"]}',
              " ".join(e["lines"]))
    write(e["file"], T, svg)


# ==========================================================================
# STACK: RoCEv2 packet anatomy + toolbox
# ==========================================================================
def build_packet(T):
    W, H = CARD_W, 372
    b = [window(4, 4, W - 14, H - 14, T, "ROCEV2.PCAP")]
    x, w = 22, W - 14 - 36 - 22
    b.append(text(x, 62, "anatomy of a RoCEv2 packet", 14, T["muted"], family=MONO))
    layers = [
        ("ETH", "Ethernet", "dst · src · type", "l_eth"),
        ("IP", "IPv4 / IPv6", "proto 17", "l_ip"),
        ("UDP", "UDP", "dport 4791", "l_udp"),
        ("BTH", "IB transport", "opcode · QPN · PSN", "l_bth"),
        ("DATA", "RDMA payload", "send · write · read", "l_data"),
        ("ICRC", "invariant CRC", "4 bytes", "l_icrc"),
    ]
    y0, rh, gap = 78, 36, 6
    for i, (tag, name, det, key) in enumerate(layers):
        yy = y0 + i * (rh + gap)
        b.append(box(x, yy, w, rh, T[key], T["line"], 2))
        b.append(rect(x + 2, yy + 2, 58, rh - 4, T["card"]))
        b.append(rect(x + 60, yy + 2, 2, rh - 4, T["line"]))
        b.append(ptext(tag, x + 31, yy + (rh - 14) / 2, 2, T["text"], anchor="middle"))
        b.append(text(x + 74, yy + 23, name, 14, T["text"], weight=600))
        b.append(text(x + w - 12, yy + 23, det, 12, T["muted"], family=MONO, anchor="end"))
        b.append(f'<rect class="sel sel{i}" x="{x + 2}" y="{yy + 2}" width="{w - 4}" height="{rh - 4}" '
                 f'fill="{T["cyan"]}" opacity="0"/>')
    # cursor walks down the stack and lingers on BTH
    css = [SPARKLE_CSS]
    dur = 9
    stops = [(0, 0, 10), (1, 10, 20), (2, 20, 30), (3, 30, 72), (4, 72, 82), (5, 82, 92)]
    kf = []
    for i, a, bb in stops:
        yy = y0 + i * (rh + gap) + 12
        kf.append(f"{a}%{{transform:translate(0px,{yy}px)}}")
        css.append(f".sel{i}{{animation:sel{i} {dur}s step-end infinite}}"
                   f"@keyframes sel{i}{{0%{{opacity:0}}{a}%{{opacity:.28}}{bb}%{{opacity:0}}100%{{opacity:0}}}}")
    kf.append(f"92%{{transform:translate(0px,{y0 + 3 * (rh + gap) + 12}px)}}")
    css.append(f".cursor{{transform:translate(0px,{y0 + 3 * (rh + gap) + 12}px);"
               f"animation:walk {dur}s step-end infinite}}@keyframes walk{{{''.join(kf)}}}")
    b.append(f'<g class="cursor">{pixels(S.CURSOR, {"k": "#262A56", "w": "#FFFFFF"}, x + w - 8, 0, 2.5)}</g>')
    # "my tests live here" note on BTH
    by = y0 + 3 * (rh + gap)
    b.append(hand_circle(x + 31, by + rh / 2, 30, 15, T["pink2"]))
    b.append(sparkle(x + w - 4, by + 1, 2.5, T["pink2"], 0.3, 3.0, big=3))
    yy = y0 + 6 * (rh + gap) + 14
    b.append(text(x, yy, "↑ the BTH layer is where my tests live", 12.5, T["muted"], family=MONO))
    svg = doc(W, H, "".join(b), "".join(css), "Anatomy of a RoCEv2 packet",
              "Ethernet, IP, UDP port 4791, InfiniBand base transport header, RDMA payload, invariant CRC.")
    write("stack-packet", T, svg)


def build_toolbox(T):
    W, H = CARD_W, 372
    b = [window(4, 4, W - 14, H - 14, T, "TOOLBOX/")]
    x = 22
    groups = [
        ("I WRITE", [("c", "C"), ("bash", "bash")], "ON", [("linux", "linux"), ("docker", "docker")]),
        ("I DEBUG WITH", [("gdb", "gdb"), ("wireshark", "wireshark"), ("tcpdump", "tcpdump"),
                          ("ixanvl", "IxANVL"), ("pytest", "pytest")], None, None),
        ("I SHIP WITH", [("git", "git"), ("make", "make"), ("jira", "jira")], None, None),
    ]
    cell = 70
    yy = 52
    for label, items, label2, items2 in groups:
        b.append(ptext(label, x, yy, 2, T["pink2"]))
        if label2:
            b.append(ptext(label2, x + cell * 2 + 34, yy, 2, T["pink2"]))
        ty = yy + 22
        for i, (ic, cap) in enumerate(items):
            cx = x + i * cell
            b.append(icon_tile(cx + 7, ty, ic, T, 48, 3))
            b.append(text(cx + 31, ty + 66, cap, 11.5, T["muted"], family=MONO, anchor="middle"))
        if items2:
            for i, (ic, cap) in enumerate(items2):
                cx = x + cell * 2 + 34 + i * cell
                b.append(icon_tile(cx + 7, ty, ic, T, 48, 3))
                b.append(text(cx + 31, ty + 66, cap, 11.5, T["muted"], family=MONO, anchor="middle"))
        yy += 104
    # a dotted divider between first-row groups, hand-drawn
    b.append(f'<path d="M{x + cell * 2 + 18} 56 Q{x + cell * 2 + 15} 100 {x + cell * 2 + 19} 140" '
             f'stroke="{T["line"]}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round" fill="none" opacity="0.6"/>')
    b.append(sparkle(W - 42, 360 - 52, 3, T["yellow"], 1.1, 3.5, big=3))
    b.append(sparkle(W - 70, 360 - 30, 2, T["cyan2"], 2.0, 3.0, big=3))
    svg = doc(W, H, "".join(b), SPARKLE_CSS, "Toolbox",
              "Writes C and Bash on Linux and Docker; debugs with gdb, Wireshark, tcpdump, "
              "IxANVL and pytest; ships with git, make and Jira.")
    write("stack-toolbox", T, svg)


# ==========================================================================
# PROJECT CARDS
# ==========================================================================
def build_project(T, p):
    W, H = CARD_W, 268
    b = [window(4, 4, W - 14, H - 14, T, p["bar"], bar="bar2")]
    x = 22
    b.append(icon_tile(x, 46, p["icon"], T, 52, 3))
    b.append(text(x + 66, 66, p["name"], 18, T["text"], weight=700))
    b.append(text(x + 66, 88, p["kind"], 12.5, T["muted"], family=MONO))
    yy = 128
    for ln in p["lines"]:
        b.append(text(x, yy, ln, 14.5, T["text"]))
        yy += 21
    cx = x
    for tag in p["tags"]:
        c, w = chip(cx, yy - 4, tag, T, fill=T["card2"])
        b.append(c)
        cx += w + 8
    b.append(text(x, yy + 54, "✦ " + p["note"], 12, T["muted"], family=MONO))
    b.append(sparkle(W - 40, 70, 3, T["pink2"], 0.8, 3.3, big=3))
    svg = doc(W, H, "".join(b), SPARKLE_CSS, p["name"], " ".join(p["lines"]))
    write(p["file"], T, svg)


# ==========================================================================
# BACKSTORY: education + off the clock
# ==========================================================================
def build_education(T):
    W, H = CARD_W, 252
    b = [window(4, 4, W - 14, H - 14, T, "EDUCATION")]
    x = 22
    b.append(icon_tile(x, 46, "cap", T, 52, 3))
    b.append(text(x + 66, 66, "B.Tech, Computer Science", 18, T["text"], weight=700))
    b.append(text(x + 66, 88, "Sikkim Manipal Institute", 13.5, T["muted"]))
    b.append(text(x + 66, 106, "of Technology", 13.5, T["muted"]))
    c, w = chip(x, 120, "2021 → 2025", T, fill=T["card"])
    b.append(c)
    # pixel Himalaya along the bottom of the window
    mx, my, u = 7, H - 14 - 3 - 11 * 3 + 4, 3
    pal = {"k": T["line"], "w": T["mtnsnow"], "m": T["mtn"]}
    m = [r * 2 for r in S.MOUNTAINS]
    clip = f'<clipPath id="mc"><rect x="7" y="0" width="{W - 14 - 6}" height="{H - 14 - 3 + 4}"/></clipPath>'
    b.append(clip + f'<g clip-path="url(#mc)">' + pixels(m, pal, mx, my, u) + "</g>")
    b.append(sparkle(W - 60, 140, 3, T["yellow"], 0.2, 3.9, big=3))
    b.append(sparkle(W - 120, 168, 2, T["cyan2"], 1.4, 3.1, big=3))
    svg = doc(W, H, "".join(b), SPARKLE_CSS, "Education",
              "B.Tech in Computer Science, Sikkim Manipal Institute of Technology, 2021 to 2025.")
    write("edu", T, svg)


def build_offclock(T):
    W, H = CARD_W, 252
    b = [window(4, 4, W - 14, H - 14, T, "OFF THE CLOCK", bar="bar2")]
    x = 22
    items = [
        ("pencil", "I draw, for hire", ["book covers, and every illustration", "in a children's book"]),
        ("heart", "Winter drives", ["collecting & handing out warm", "clothes, with my family"]),
    ]
    yy = 46
    for ic, head, lines in items:
        b.append(icon_tile(x, yy, ic, T, 52, 3))
        b.append(text(x + 66, yy + 18, head, 16, T["text"], weight=700))
        for i, ln in enumerate(lines):
            b.append(text(x + 66, yy + 38 + i * 18, ln, 13.5, T["muted"]))
        yy += 90
    b.append(sparkle(W - 44, 60, 3, T["pink2"], 1.0, 3.4, big=3))
    svg = doc(W, H, "".join(b), SPARKLE_CSS + BOIL_CSS, "Off the clock",
              "Illustrator taking commissions: book covers and a children's book. "
              "Winter clothing drives with family.")
    write("offclock", T, svg)


# ==========================================================================
# QUOTE
# ==========================================================================
def build_quote(T, mobile=False):
    import textwrap
    if mobile:
        W, wrap, size, lead, u, qu = 400, 27, 19, 28, 3, 4
    else:
        W, wrap, size, lead, u, qu = 840, 46, 24, 34, 4, 6
    lines = textwrap.wrap(CONTENT["quote"], wrap)
    wy = 16 * u
    body_h = 26 + 40 + len(lines) * lead + 30 + 34
    H = wy + body_h + 12
    wx, ww = (6, 822) if not mobile else (4, 386)
    b = [window(wx, wy, ww, body_h, T, "QUOTE.TXT", bar="bar2", shadow=6)]
    qp = {"k": T["pink2"]}
    b.append(pixels([r[::-1] for r in S.QUOTE_MARK[::-1]], qp, wx + 22 + (16 if not mobile else 0), wy + 46, qu))
    b.append(pixels(S.QUOTE_MARK, qp, wx + ww - 22 - 7 * qu - (16 if not mobile else 0), wy + body_h - 26 - 5 * qu, qu))
    cx = wx + ww / 2
    cy = wy + 26 + 40 + size * 0.75
    for i, ln in enumerate(lines):
        b.append(text(cx, cy + i * lead, ln, size, T["text"], family=SERIF, italic=True, anchor="middle"))
    b.append(text(cx, cy + len(lines) * lead + 8, CONTENT["quote_by"], 13 if mobile else 14,
                  T["muted"], family=MONO, anchor="middle"))
    # the cat, loafing on the window, tail hanging over the edge
    lx = wx + ww - 34 * u - (90 if mobile else 140)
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
    spark = (((110, 40, 3, T["yellow"], 0.2, 3.7), (300, 28, 2, T["cyan2"], 1.3, 3.0),
              (790, 34, 3, T["pink2"], 2.0, 3.4)) if not mobile else
             ((40, 30, 3, T["yellow"], 0.2, 3.7), (140, 20, 2, T["cyan2"], 1.3, 3.0)))
    for (sx_, sy_, u_, col, d, dur) in spark:
        b.append(sparkle(sx_, sy_, u_, col, d, dur, big=3 if u_ < 3 else 4))
    svg = doc(W, H, "".join(b), "".join(css), "A favourite quote",
              CONTENT["quote"] + " " + CONTENT["quote_by"])
    write("quote-mobile" if mobile else "quote", T, svg)


# ==========================================================================
# FOOTER, BUTTONS, PET
# ==========================================================================
def build_footer(T, mobile=False):
    W, H = (400, 196) if mobile else (840, 150)
    b = []
    css = [SPARKLE_CSS]
    cy = H - 32
    b.append(f'<path d="M0 {cy} H{W}" stroke="{T["line"]}" stroke-width="4" opacity="0.85"/>')
    n = 3 if mobile else 5
    span = W + 60
    for i, col in enumerate((T["pink"], T["cyan"], T["yellow"], T["pink"], T["cyan"])[:n]):
        b.append(f'<g class="pk" style="animation-delay:-{i * 11 / n:.2f}s">'
                 f'{box(-30, cy - 8, 22, 16, col, T["line"], 2)}{rect(-24, cy - 4, 10, 2, T["line"])}</g>')
    css.append(f".pk{{animation:pk {11 if not mobile else 7}s steps({span // 8}) infinite}}"
               f"@keyframes pk{{from{{transform:translateX(0)}}to{{transform:translateX({span}px)}}}}")
    u = 3 if mobile else 4
    px = 24 if mobile else 120
    py = cy - 12
    b.append(box(px - 10, py - 8, 28 * u + 20, 16, T["pink"], T["line"], 3))
    sx, sy = px, py - 13 * u + 6
    b.append(pixels(S.CAT_SLEEP, CAT, sx, sy, u))
    for (zx, zy, d, s) in ((sx + 20, sy - 14, 0, 2), (sx + 4, sy - 34, 0.8, 2.5), (sx - 10, sy - 56, 1.6, 3)):
        b.append(f'<g class="zz" style="animation-delay:-{d}s">{ptext("Z", zx, zy, s, T["cyan2"])}</g>')
    css.append(".zz{animation:zz 2.4s steps(4) infinite}"
               "@keyframes zz{0%{opacity:0;transform:translate(0,6px)}30%{opacity:1}"
               "100%{opacity:0;transform:translate(-6px,-12px)}}")
    if mobile:
        tx = 150
        lines = ["THANKS FOR", "STOPPING BY"]
        for i, ln in enumerate(lines):
            b.append(ptext(ln, tx, 28 + i * 32, 3, T["text"]))
        tw = pf.width("STOPPING BY", 3)
        b.append(squiggle(tx, 28 + 32 + 30, tw, T["pink2"]))
        b.append(text(tx, 118, "packet is on night shift.", 12, T["muted"], family=MONO))
        b.append(sparkle(tx + tw + 18, 26, 3, T["pink2"], 1.6, 3.2))
    else:
        tx = 330
        tw = pf.width("THANKS FOR STOPPING BY", 3)
        b.append(ptext("THANKS FOR STOPPING BY", tx, 46, 3, T["text"]))
        b.append(squiggle(tx, 78, tw, T["pink2"]))
        b.append(text(tx, 100, "packet the cat is on night shift. be quiet.", 13, T["muted"], family=MONO))
        b.append(sparkle(tx - 26, 50, 3, T["yellow"], 0.4, 3.6))
        b.append(sparkle(tx + tw + 30, 40, 3, T["pink2"], 1.6, 3.2))
    svg = doc(W, H, "".join(b), "".join(css), "Thanks for stopping by",
              "Packet the pixel cat asleep on a cushion while packets travel along a cable.")
    write("footer-mobile" if mobile else "footer", T, svg)


def build_button(T, slug, label, icon=None, fill="bar"):
    s = 2
    tw = pf.width(label, s)
    iw = 26 if icon else 0
    W, H = tw + iw + 40 + 6, 46
    b = [rect(6, 6, W - 6, H - 6, T["shadow"], ' opacity="0.9"' if T["name"] == "light" else ' opacity="0.55"'),
         box(0, 0, W - 6, H - 6, T[fill], T["line"], 3)]
    x = 17
    if icon:
        b.append(pixels(S.HEART if icon == "heart" else S.ICONS[icon], {"k": T["bartext"], "p": T["card"], "w": T["card"]},
                        x, (H - 6 - 6 * 3) / 2, 3))
        x += iw
    b.append(ptext(label, x, (H - 6 - 14) / 2, s, T["bartext"]))
    svg = doc(W, H, "".join(b), "", label.title())
    write(f"btn-{slug}", T, svg)


def build_pet(T):
    W, H = 420, 210
    b = [window(4, 4, W - 14, H - 14, T, "PURR.EXE")]
    u = 5
    cx, cy = 40, H - 14 - 3 - 23 * u - 6
    b.append(pixels(S.CAT_SIT, CAT, cx, cy, u, overlays=S.EYES_HAPPY,
                    extra=(S.TAIL_RIGHT, S.TAIL_ORIGIN)))
    css = []
    for i, (hx, d) in enumerate(((cx + 30, 0), (cx + 80, 0.9), (cx + 55, 1.8))):
        b.append(f'<g class="ht" style="animation-delay:-{d}s">'
                 f'{pixels(S.HEART, {"k": "#262A56", "p": "#FF8DBF", "w": "#FFFFFF"}, hx, cy - 4, 3)}</g>')
    css.append(".ht{animation:ht 2.7s steps(9) infinite}"
               "@keyframes ht{0%{opacity:0;transform:translate(0,10px)}20%{opacity:1}"
               "80%{opacity:1}100%{opacity:0;transform:translate(0,-34px)}}")
    # speech bubble
    bx, by, bw, bh = 196, 64, 186, 78
    b.append(box(bx, by, bw, bh, T["card2"], T["line"], 3))
    b.append(pixels(["....kc", "...kcc", "..kccc", ".kkkkc"],
                    {"k": T["line"], "c": T["card2"]}, bx - 15, by + bh - 30, 3))
    b.append(ptext("PRRRR...", bx + 18, by + 18, 2.5, T["text"]))
    b.append(ptext("ACK ♥", bx + 18, by + 46, 2.5, T["pink2"]))
    svg = doc(W, H, "".join(b), "".join(css), "Packet the cat, purring",
              "The pixel cat with happy closed eyes and little hearts floating up. It says: prrrr... ACK.")
    write("pet", T, svg)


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
    labels = [("experience", "01", "EXPERIENCE", "packet"), ("stack", "02", "STACK", "nic"),
              ("projects", "03", "PROJECTS", "ixanvl"), ("backstory", "04", "BACKSTORY", "cap")]
    for T in THEMES:
        build_hero(T)
        build_hero_mobile(T)
        for slug, num, title, icon in labels:
            build_label(T, slug, num, title, icon)
        for e in CONTENT["experience"]:
            build_experience(T, e)
        build_packet(T)
        build_toolbox(T)
        for p in CONTENT["projects"]:
            build_project(T, p)
        build_education(T)
        build_offclock(T)
        build_quote(T)
        build_quote(T, mobile=True)
        build_footer(T)
        build_footer(T, mobile=True)
        build_button(T, "linkedin", "LINKEDIN ↗")
        build_button(T, "pet", "PET PACKET", icon="heart", fill="bar2")
        build_pet(T)
    build_avatar_svg()
    if "--avatar" in sys.argv:
        build_avatar_png()
    print("built", len(os.listdir(ASSETS)), "files in", os.path.normpath(ASSETS))


if __name__ == "__main__":
    main()
