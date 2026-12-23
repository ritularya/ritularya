# Design notes

This is how the profile is put together, and how to change it.

## The idea: pixels and pen

The profile is a small retro desktop ("ritul.os"). Every section is a window
with a title bar, three buttons and a hard drop shadow. The engineering side is
drawn in **pixels**. The illustrator side shows up as **hand-drawn ink** on
top: emphasis marks, squiggly underlines, loose circles. The hand-drawn marks
redraw themselves twice a second, like a hand-drawn animation.

**Packet**, an orange tabby with a cyan collar and a yellow tag, lives on the
page. In the header Packet sits on two sketchbooks next to a computer that
scrolls a packet capture. Packet also loafs on the quote window and sleeps
on the footer line.

## Layout

1. **Header:** the ritul.os window, with the name and four chips: Research
   and Development, Software Engineer, RDMA Protocols, Illustrator.
2. **Intro:** two short lines of real text.
3. **Experience and Stack:** two columns. Each column is one 400px image with
   its own heading, so they sit side by side on desktop and stack on phones.
4. **Quote.**
5. **LinkedIn** and **Portfolio** buttons, left-aligned.
6. **Footer:** the sleeping cat and the sign-off.

## Palette

Pink and blue are the main colours in both themes, with different
treatments:
- **Light:** soft pastels with navy ink, so the page doesn't look washed out.
- **Dark:** the same pink and blue relationship, in soft, matched tones that
  still stand out on the indigo background.

The colours are set separately in `LIGHT` and `DARK` in `tools/build.py`, so
a change to one theme doesn't affect the other.

| role | light | dark |
|---|---|---|
| ink (lines, text) | `#262A56` | `#A9AEEE` lines / `#F5F0FF` text |
| window | `#FFFBF5` cream | `#15183A` indigo |
| pink (bars / accent) | `#F8CADF` / `#C2588C` | `#EBA6C8` / `#F1B4D2` |
| blue (bars / accent) | `#C6E6F4` / `#4A92B6` | `#A6D0EA` / `#AFD7EF` |
| Packet | `#F29B4B` orange, `#D9722F` stripes | same |

There are three typefaces:
- An original pixel font (capitals, lowercase and digits) for titles and
  chips. It is drawn as SVG paths, so no font has to load.
- The system sans-serif for body copy, and the system monospace for technical
  labels.
- Georgia italic, only for the quote.

## Light and dark mode

Each image has a `-light.svg` and a `-dark.svg`, chosen with
`<picture><source media="(prefers-color-scheme: dark)">`. The windows have
their own backgrounds, so they still read if GitHub's theme and the OS theme
disagree.

The header, quote and footer also have a portrait `-mobile-`
version, used when the screen is 700px wide or less.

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
- **Experience and header chips:** also in `CONTENT`.
- **Sprites and icons:** `tools/sprites.py`. Each one is a text grid, one
  character per pixel.
- **Intro text:** written directly in `README.md`.

`assets/avatar.png` (504×504) is the profile picture. Upload it at
github.com/settings/profile.
