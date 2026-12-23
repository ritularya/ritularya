"""Pixel-art sprites for the profile.

Every sprite is a list of equal-length strings. Each character is one pixel;
`.` is transparent and every other character is a key into a palette
(see `theme.py`). Keep the grids readable: they are the source artwork.

Palette keys used by the cat
  k  outline / eyes          o  orange fur        d  darker stripes
  w  white chest & muzzle    p  pink ears & nose  b  blush
  c  cyan collar             y  yellow tag
"""

# --------------------------------------------------------------------------
# Bit: the cat. Sitting, front-facing. 24 x 23.
# --------------------------------------------------------------------------
CAT_SIT = [
    "..k............k........",
    ".kok..........kok.......",
    ".kpok........kopk.......",
    ".kppokkkkkkkkoppk.......",
    ".kooooooooooooook.......",
    ".kooooodoodoooook.......",
    ".kooooooddooooook.......",
    ".kookkooooookkook.......",
    ".kdokkooooookkodk.......",
    ".kobbwwwppwwwbbok.......",
    ".koowwwkwwkwwwook.......",
    "..kowwwwkkwwwwok........",
    "..kcccccyyccccck........",
    "..koowwwyywwwook........",
    ".koodowwwwwwodook.......",
    ".koodowwwwwwodook.......",
    ".koooowwwwwwooook.......",
    ".kodoowwwwwwoodok.......",
    ".kodooowwwwooodok.......",
    ".koookwwkkwwkoook.......",
    ".kodokwwkkwwkodok.......",
    ".koookwwkkwwkoook.......",
    "..kkkkkkkkkkkkkk........",
]

# Tail frames, drawn on top of CAT_SIT at (col 16, row 12).
TAIL_UP = [
    "...kk..",
    "..kook.",
    "..kddk.",
    "..kook.",
    "..kook.",
    "..kddk.",
    "..kook.",
    ".kook..",
    "kook...",
    "ook....",
    "kk.....",
]
TAIL_RIGHT = [
    "....kk.",
    "...kook",
    "...kddk",
    "..kook.",
    "..kook.",
    "..kddk.",
    "..kook.",
    ".kook..",
    "kook...",
    "ook....",
    "kk.....",
]
TAIL_LEFT = [
    "..kk...",
    ".kook..",
    ".kddk..",
    "..kook.",
    "..kook.",
    "..kddk.",
    "..kook.",
    ".kook..",
    "kook...",
    "ook....",
    "kk.....",
]
TAIL_ORIGIN = (16, 12)

# Overlays: list of (col, row, key). Drawn on top of the head.
EYES_CLOSED = [(4, 7, "o"), (5, 7, "o"), (12, 7, "o"), (13, 7, "o"),
               (4, 8, "k"), (5, 8, "k"), (12, 8, "k"), (13, 8, "k")]
EYES_HAPPY = [(4, 7, "k"), (5, 7, "k"), (12, 7, "k"), (13, 7, "k"),
              (3, 8, "k"), (4, 8, "o"), (5, 8, "o"), (6, 8, "k"),
              (11, 8, "k"), (12, 8, "o"), (13, 8, "o"), (14, 8, "k")]
EYES_LOOK_RIGHT = [(4, 7, "k"), (5, 7, "k"), (12, 7, "k"), (13, 7, "k"),
                   (4, 8, "k"), (5, 8, "w"), (12, 8, "k"), (13, 8, "w")]
# Left ear folds for a moment (twitch).
EAR_TWITCH = [(2, 0, "."), (1, 1, "."), (2, 1, "k"), (3, 1, "."),
              (1, 2, "k"), (2, 2, "o"), (3, 2, "k"), (4, 2, "k")]


# --------------------------------------------------------------------------
# Bit, loafing on top of a window (head front, body to the right). 34 x 14.
# --------------------------------------------------------------------------
CAT_LOAF = [
    "..k............k..................",
    ".kok..........kok.................",
    ".kpok........kopk.................",
    ".kppokkkkkkkkoppk.................",
    ".kooooooooooooook.................",
    ".kooooodoodoooookkkkkkkkkkkk......",
    ".kooooooddooooookooodoooodookk....",
    ".kooooooooooooookoooodoooodoook...",
    ".kdokkookkookkodkoodooooodoooook..",
    ".kobbwwwppwwwbbokoodoooooodoooook.",
    ".koowwwkwwkwwwookoooooooooooooook.",
    "..kowwwwkkwwwwokoooooooooooooddok.",
    ".kwwwkwwwwwwkwwwkoooooooooooooook.",
    ".kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk..",
]
# Closed, content eyes are baked into the loaf above (row 8 lines).
# Tail hanging over the edge of whatever Bit is lying on; drawn at (29, 11).
TAIL_HANG_A = [
    "kok.",
    "kok.",
    "kdk.",
    "kok.",
    "kok.",
    "kdk.",
    "kok.",
    ".k..",
]
TAIL_HANG_B = [
    "kok.",
    "kok.",
    ".kdk",
    ".kok",
    ".kok",
    ".kdk",
    ".kok",
    "..k.",
]
TAIL_HANG_ORIGIN = (29, 12)


# --------------------------------------------------------------------------
# Bit, asleep and curled up (side view, head on the left). 28 x 13.
# --------------------------------------------------------------------------
CAT_SLEEP = [
    "..k.....k...................",
    ".kpk...kpk.....kkkkkkkk.....",
    ".kppkkkppk..kkkoooddookkk...",
    ".koooooook.koooooooddoooook.",
    ".koododookoooooooooddoooook.",
    ".kokkokkokooooooooooddooook.",
    ".kbwwpwwbkoooooooooooddoook.",
    ".kowwkwwokoooooooooooodddok.",
    "..kwwwwwkooooooooooooooddok.",
    "...kkkkkoooooooooooooooddk..",
    "..koddoooddoooddoooooooook..",
    "...kkkkkkkkkkkkkkkkkkkkkk...",
]


# --------------------------------------------------------------------------
# Small icons, 12 x 12. `k` = theme ink, colour keys from theme.ICON.
# --------------------------------------------------------------------------
ICONS = {
    "c": [
        "............",
        ".kkkkkkkkkk.",
        "kcccccccccck",
        "kcccwwwwwcck",
        "kccwwccccwck",
        "kccwwcccccck",
        "kccwwcccccck",
        "kccwwccccwck",
        "kcccwwwwwcck",
        "kcccccccccck",
        ".kkkkkkkkkk.",
        "............",
    ],
    "bash": [
        "............",
        "kkkkkkkkkkkk",
        "kppppppppppk",
        "kkkkkkkkkkkk",
        "knnnnnnnnnnk",
        "knwnnnnnnnnk",
        "knnwnnnnnnnk",
        "knwnnnnnnnnk",
        "knnnnwwwnnnk",
        "knnnnnnnnnnk",
        "kkkkkkkkkkkk",
        "............",
    ],
    "gdb": [
        "...k....k...",
        "....k..k....",
        "...kkkkkk...",
        "k.kppppppk.k",
        ".kkppppppkk.",
        "..kpkppkpk..",
        "kkkppppppkkk",
        "..kppppppk..",
        ".kkppppppkk.",
        "k..kppppk..k",
        "....kkkk....",
        "............",
    ],
    "wireshark": [
        "............",
        ".....k......",
        "....kck.....",
        "....kcck....",
        "...kccck....",
        "...kcccck...",
        "..kccccck...",
        "..kcccccck..",
        "kkkkkkkkkkkk",
        ".cc..cc..cc.",
        "c..cc..cc..c",
        "............",
    ],
    "tcpdump": [
        "............",
        ".kkkk.......",
        "kwwwwk......",
        "kwccwk......",
        "kwccwk......",
        "kwwwwk......",
        ".kkkkkk.....",
        "......kk....",
        ".......kk...",
        "..ppp...kk..",
        ".p...p...k..",
        "p.....pp....",
    ],
    "ixanvl": [
        "..kkkkkkkk..",
        ".kwwwwwwwwk.",
        ".kwwwwwwwwk.",
        ".kwcwkkkwwk.",
        ".kcwwwwwwwk.",
        ".kwwwwwwwwk.",
        ".kwcwkkkwwk.",
        ".kcwwwwwwwk.",
        ".kwwwwwwwwk.",
        ".kwpwkkkwwk.",
        ".kwwwwwwwwk.",
        "..kkkkkkkk..",
    ],
    "pytest": [
        "...kkkkkk...",
        "....kwwk....",
        "....kwwk....",
        "....kwwk....",
        "...kwwwwk...",
        "..kwwwwwwk..",
        "..kccccccw..",
        ".kccwccccck.",
        ".kccccwccck.",
        "kccwccccccck",
        "kkkkkkkkkkkk",
        "............",
    ],
    "linux": [
        "....kkkk....",
        "...kkkkkk...",
        "...kwkkwk...",
        "...kkyykk...",
        "..kkwyywkk..",
        "..kwwwwwwk..",
        ".kkwwwwwwkk.",
        ".kkwwwwwwkk.",
        "..kwwwwwwk..",
        ".yykwwwwkyy.",
        "yyyykkkkyyyy",
        "............",
    ],
    "git": [
        "............",
        "..kk....kk..",
        ".kppk..kcck.",
        ".kppk..kcck.",
        "..kk....kk..",
        "...k....k...",
        "...k...k....",
        "...k..k.....",
        "...kkk......",
        "..kk........",
        ".kppk.......",
        "..kk........",
    ],
    "docker": [
        "............",
        "....kkkk....",
        "....kcck....",
        ".kkkkkkkkkk.",
        ".kcckcckcck.",
        ".kkkkkkkkkk.",
        "kpppppppppkc",
        "kppwpppppkc.",
        "kppppppppk..",
        ".kpppppkk...",
        "..kkkkk.....",
        "............",
    ],
    "make": [
        "............",
        ".....kk.....",
        "..k.kyyk.k..",
        ".kykyyyykyk.",
        "..kyykkyyk..",
        "kkyyk..kyykk",
        "kyyyk..kyyyk",
        "..kyykkyyk..",
        ".kykyyyykyk.",
        "..k.kyyk.k..",
        ".....kk.....",
        "............",
    ],
    "jira": [
        "............",
        "............",
        "kkkkkkkkkkkk",
        "kccccckcccck",
        "kcwwwcccccck",
        ".kcccckccck.",
        ".kcwwwcccck.",
        "kccccckcccck",
        "kcwwcccccck.",
        "kkkkkkkkkkkk",
        "............",
        "............",
    ],
}

ICONS.update({
    # a packet: header (pink) + payload lines, with a little tick
    "packet": [
        "............",
        "kkkkkkkkkk..",
        "kppppppppk..",
        "kkkkkkkkkk..",
        "kwccwwccwk..",
        "kwwwwwwwwk..",
        "kwccccwwwk..",
        "kwwwwwwwk.kk",
        "kwcccwwk.kk.",
        "kwwwwwwkkk..",
        "kkkkkkkkk...",
        "............",
    ],
    # a network card / chip
    "nic": [
        "..k.k.k.k...",
        "..k.k.k.k...",
        "kkkkkkkkkkk.",
        "kcccccccccck",
        "kcckkkkkccck",
        "kcckppppkcck",
        "kcckppppkcck",
        "kcckkkkkccck",
        "kcccccccccck",
        "kkkkkkkkkkkk",
        ".kk.kk..kk..",
        "............",
    ],
    "cap": [
        "............",
        ".....kk.....",
        "...kkcckk...",
        ".kkccccccckk",
        "kccccccccck.",
        ".kkccccckkyk",
        "...kkkkk..yk",
        "...knnnk..y.",
        "...knnnk.yyy",
        "....kkk..yyy",
        "............",
        "............",
    ],
    "pencil": [
        "........kk..",
        ".......kppk.",
        "......kkppk.",
        ".....kyykk..",
        "....kyyyk...",
        "...kyyyk....",
        "..kyyyk.....",
        ".kwyyk......",
        ".kwwk.......",
        "kkkk........",
        "kk..........",
        "............",
    ],
    "heart": [
        "............",
        ".kkk...kkk..",
        "kpppk.kpppk.",
        "kpwppkppppk.",
        "kpwpppppppk.",
        "kpppppppppk.",
        ".kpppppppk..",
        "..kpppppk...",
        "...kpppk....",
        "....kpk.....",
        ".....k......",
        "............",
    ],
})

CURSOR = [
    "k.......",
    "kk......",
    "kwk.....",
    "kwwk....",
    "kwwwk...",
    "kwwwwk..",
    "kwwwwwk.",
    "kwwwwwwk",
    "kwwwkkkk",
    "kwwk....",
    "kwk.....",
    "kk......",
]

HEART = [
    ".kk.kk.",
    "kppkppk",
    "kpwpppk",
    ".kpppk.",
    "..kpk..",
    "...k...",
]

SPARKLE = {
    1: ["x"],
    2: [".x.", "xxx", ".x."],
    3: ["..x..", "..x..", "xxxxx", "..x..", "..x.."],
    4: ["...x...", "...x...", "..xxx..", "xxxxxxx", "..xxx..", "...x...", "...x..."],
}

# Pixel "quote" marks for the quote window.
QUOTE_MARK = [
    "kkk.kkk",
    "kkk.kkk",
    "kkk.kkk",
    ".k...k.",
    "k...k..",
]

MOUNTAINS = [
    "..............k...........................................",
    ".............kwk.......................k..................",
    "............kwwwk.....................kwk.................",
    "...........kwwwwwk...................kwwwk................",
    "..........kwwmwwmmk.......k.........kwwwwwk.......k.......",
    ".........kmmmmwmmmmk.....kwk.......kwmwwmwwk.....kwk......",
    "........kmmmmmmmmmmmk...kwwwk.....kmmmmmmmmmk...kwwwk.....",
    ".......kmmmmmmmmmmmmmk.kmwwmmk...kmmmmmmmmmmmk.kmmwmmk....",
    "......kmmmmmmmmmmmmmmmkmmmmmmmk.kmmmmmmmmmmmmmkmmmmmmmk...",
    ".....kmmmmmmmmmmmmmmmmmmmmmmmmmkmmmmmmmmmmmmmmmmmmmmmmmk..",
    "....kmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmk.",
]
