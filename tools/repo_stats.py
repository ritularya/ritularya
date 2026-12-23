#!/usr/bin/env python3
"""Draws the GitHub stats card from live GitHub data (light, dark, desktop, mobile).

    python3 tools/repo_stats.py [user]          # fetch from the GitHub API
    python3 tools/repo_stats.py --pending       # "waiting for first run" card

It counts the user's public, non-fork repositories (leaving out the profile
repo itself), and for each language GitHub detects, how many of those
repositories use it. It runs in .github/workflows/repo-stats.yml, which
commits the cards only when the numbers change. If the API call fails,
nothing is written, so the last good cards stay up.

Uses the standard library only. Set GITHUB_TOKEN to avoid the 60-requests-an-hour
anonymous limit (the workflow does this for you).
"""
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import build as B  # noqa: E402  (shares the themes, window chrome and pixel font)
import pixelfont as pf  # noqa: E402

API = "https://api.github.com"
MAX_ROWS = 5


def get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-repo-stats",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(user):
    repos, page = [], 1
    while True:
        batch = get(f"{API}/users/{user}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    mine = [r for r in repos
            if not r.get("fork") and not r.get("private") and r["name"].lower() != user.lower()]
    langs = {}
    for r in mine:
        used = get(f"{API}/repos/{user}/{r['name']}/languages") or {}
        if not used and r.get("language"):
            used = {r["language"]: 0}
        for name, size in used.items():
            n, b = langs.get(name, (0, 0))
            langs[name] = (n + 1, b + size)
    ranked = sorted(langs.items(), key=lambda kv: (-kv[1][0], -kv[1][1], kv[0].lower()))
    return {"repos": len(mine), "languages": [(k, v[0]) for k, v in ranked]}


def card(T, data, mobile):
    W = 400 if mobile else 840
    wx, ww = (4, 386) if mobile else (46, 744)
    wy = 4
    pending = data is None
    langs = [] if pending else data["languages"]
    rows = langs[:MAX_ROWS]
    rest = langs[MAX_ROWS:]
    row_h = 26
    list_h = max(1, len(rows)) * row_h + (20 if rest else 0)
    if mobile:
        top_h = 96
        body_h = 26 + 3 + top_h + 28 + list_h + 26
    else:
        body_h = 26 + 3 + 24 + max(112, 28 + list_h) + 22
    H = wy + body_h + 10
    b = [B.window(wx, wy, ww, body_h, T, "GITHUB.STATS", bar="bar2", shadow=6)]
    css = [B.SPARKLE_CSS]

    # --- the count ---------------------------------------------------------
    num = "…" if pending else str(data["repos"])
    x0, y0 = wx + 26, wy + 50
    s = 7 if mobile else 8
    if pending:
        b.append(B.ptext("...", x0, y0 - 2 * s, s, T["pink2"]))
    else:
        b.append(B.ptext(num, x0 + s / 3, y0 + s / 3, s, T["name2"]))
        b.append(B.ptext(num, x0, y0, s, T["name1"]))
    nw = pf.width(num if not pending else "...", s)
    lab_x = x0 + nw + 16 if mobile else x0
    lab_y = y0 + 8 if mobile else y0 + 7 * s + 16
    b.append(B.ptext("PUBLIC REPOS", lab_x, lab_y, 2, T["text"]))
    b.append(B.text(lab_x, lab_y + 34, "forks and this profile", 11.5, T["muted"], family=B.MONO))
    b.append(B.text(lab_x, lab_y + 50, "repo not counted", 11.5, T["muted"], family=B.MONO))

    # --- languages ---------------------------------------------------------
    if mobile:
        lx, ly, lw = wx + 22, wy + 26 + 3 + top_h + 18, ww - 44
    else:
        lx, ly, lw = wx + 270, wy + 50, ww - 270 - 26
        b.append(f'<path d="M{wx + 246} {wy + 52} Q{wx + 243} {wy + 90} {wx + 247} {wy + body_h - 30}" '
                 f'stroke="{T["line"]}" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round" '
                 f'fill="none" opacity="0.6"/>')
    b.append(B.ptext("LANGUAGES ACROSS THEM", lx, ly, 2, T["pink2"]))
    ly += 26
    if pending:
        msgs = ["Filled in by the repo-stats GitHub Action",
                "after its first run (on push, daily, or",
                "from the Actions tab)."]
        for i, m in enumerate(msgs):
            b.append(B.text(lx, ly + 14 + i * 18, m, 12.5, T["muted"], family=B.MONO))
    elif not rows:
        b.append(B.text(lx, ly + 14, "Nothing public yet. Packet is guarding the drafts.",
                        12.5, T["muted"], family=B.MONO))
    else:
        top = rows[0][1]
        name_w = 104 if not mobile else 96
        cnt_w = 66
        bar_x = lx + name_w
        bar_max = lw - name_w - cnt_w - 8
        seg = 8
        for i, (name, n) in enumerate(rows):
            yy = ly + i * row_h
            b.append(B.text(lx, yy + 13, name if len(name) <= 13 else name[:12] + "…", 12.5,
                            T["text"], family=B.MONO))
            nseg = max(1, round(bar_max * n / top / seg))
            fill = T["pink"] if i % 2 == 0 else T["cyan"]
            bw = nseg * seg + 4
            b.append(B.box(bar_x, yy + 1, bw, 16, T["card2"], T["line"], 2))
            for k in range(nseg):
                b.append(B.rect(bar_x + 3 + k * seg, yy + 4, seg - 2, 10, fill))
            b.append(B.text(lx + lw, yy + 13, f"{n} repo{'s' if n != 1 else ''}", 12,
                            T["muted"], family=B.MONO, anchor="end"))
        if rest:
            more = ", ".join(n for n, _ in rest[:4]) + (" …" if len(rest) > 4 else "")
            b.append(B.text(lx, ly + len(rows) * row_h + 12, f"+ {more}", 11.5, T["muted"], family=B.MONO))
    b.append(B.sparkle(wx + ww - 30, wy + 46, 2, T["yellow"], 0.7, 3.4, big=3))

    if pending:
        desc = "GitHub stats will appear after the first workflow run."
    else:
        desc = f"{data['repos']} public repositories. Languages: " + \
               ", ".join(f"{k} ({v})" for k, v in langs) if langs else f"{data['repos']} public repositories."
    return B.doc(W, H, "".join(b), "".join(css), "GitHub repositories and languages", desc)


def write_all(data):
    for T in B.THEMES:
        for mobile in (False, True):
            name = f"stats{'-mobile' if mobile else ''}-{T['name']}.svg"
            with open(os.path.join(B.ASSETS, name), "w", encoding="utf-8") as fh:
                fh.write(card(T, data, mobile))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--pending" in sys.argv:
        write_all(None)
        print("wrote pending cards")
        return
    if "--from-json" in sys.argv:          # offline test: a file with {"repos":..,"languages":[[name,n],..]}
        with open(args[0]) as fh:
            data = json.load(fh)
    else:
        user = args[0] if args else os.environ.get("GITHUB_REPOSITORY_OWNER", "ritularya")
        data = fetch(user)
    write_all(data)
    print(json.dumps(data))


if __name__ == "__main__":
    main()
