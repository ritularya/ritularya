# Design notes

This is how the profile is put together, and how to change it.

## The idea: pixels and pen

The profile is a small retro desktop ("ritul.os"). Every section is a window
with a title bar, three buttons and a hard drop shadow. The engineering side is
drawn in **pixels**. The illustrator side shows up as **hand-drawn ink** on
top: emphasis marks, squiggly underlines, loose circles. The hand-drawn marks
redraw themselves twice a second, like a hand-drawn animation.

**Packet**, an orange tabby with a cyan collar and a yellow tag, lives on the
page. In the hero Packet sits on two sketchbooks next to a computer that
scrolls a packet capture, and blinks, glances sideways, twitches an ear and
flicks a tail. Further down Packet loafs on top of the quote window, sleeps
on the footer cable, and purrs if you open **Pet Packet**.

## Palette

| role | light | dark |
|---|---|---|
| ink (lines, text) | `#262A56` | `#9AA2FF` lines / `#F5F0FF` text |
| window | `#FFFBF3` cream | `#15183A` indigo |
| pink (title bars, accents) | `#FFADD1` / `#E2559A` | `#FF7AB8` |
| cyan (title bars, accents) | `#A8E5F8` / `#1F94BF` | `#6FE3F7` |
| yellow (sparkles, tag) | `#FFCB52` | `#FFD36B` |
| Packet | `#F29B4B` orange, `#D9722F` stripes, `#FFF7EE` white | same |

There are three typefaces:
- An original 5×7 pixel font for titles and chips. It is drawn as SVG paths,
  so no font has to load.
- The system sans-serif for body copy, and the system monospace for technical
  labels.
- Georgia italic, only for the quote.

## Light and dark mode

Each image has a `-light.svg` and a `-dark.svg`, chosen with
`<picture><source media="(prefers-color-scheme: dark)">`. The windows have
their own backgrounds, so they still read if GitHub's theme and the OS theme
disagree.

The hero, the quote and the footer also have a portrait `-mobile-` version,
used when the screen is 700px wide or less. Everything else is in pairs of
400px cards. They sit side by side on desktop and stack on phones.

## Motion

All animation is CSS inside the SVGs, and it moves in pixel-sized steps. It
stops for people who turn on *reduced motion* in their OS settings. There
are no scripts, GIFs or third-party services, so nothing breaks when a
service goes down.

## Editing

```bash
python3 tools/build.py            # rebuild every SVG (Python 3, no packages)
python3 tools/build.py --avatar   # also rebuild assets/avatar.png (needs Pillow)
```

- **Quote:** set `CONTENT["quote"]` and `CONTENT["quote_by"]` near the top of
  `tools/build.py`. It is wrapped for you, on desktop and on mobile.
- **Experience and projects:** also in `CONTENT`, one dict per card.
- **Sprites and icons:** `tools/sprites.py`. Each one is a text grid, one
  character per pixel.
- **Intro text:** written directly in `README.md`.
- **Linking a project card to a repo:** wrap its `<picture>` in
  `<a href="…">`, as the comment in `README.md` shows.

`assets/avatar.png` (504×504) is the profile picture. Upload it at
github.com/settings/profile.
