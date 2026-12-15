# Urban Rover 360

The turn-and-take-apart view of the Urban Rover at https://zaneliu94.github.io/urbanrover/, linked from
https://www.zaneliu.com/urbanrover. One page, no libraries: `index.html` and the pictures in `f/`.

It is the same page as the Benz Motorwagen 360 (`zaneliu94/benzmotorwagen`), with this project's pictures and numbers. Keep the two in
step: a change to how the page looks, loads or moves belongs in both.

## How it shows the rover

The rover is 360 pictures, shown one at a time. Nothing about what is shown is reduced: every picture, at the size the screen needs
(never less than the 1536-pixel frames the page had before). Only whole pictures are ever shown; nothing is blended.

What makes it quick is the order in which things arrive:

1. **The first picture at once.** A tiny copy of it is inside `index.html`, so the rover is on screen before anything else is fetched.
2. **The opening move's pictures**, at full size, in the order it shows them. It starts as soon as they are arriving fast enough to
   stay ahead of it. On a slow connection the ones still missing come small.
3. **Every picture in a small size** (a spread first, then the ones between), so the rover can be turned by hand almost at once.
4. **Every picture at full size**, nearest to where the rover is first.

## How it moves

- **Opening:** from the rover taken apart (picture 65) to the rover whole (picture 1), 64 pictures in about 0.8 s. It gathers speed over
  0.45 s and is then let go, coming to rest exactly as a flung rover does.
- **Drag:** the rover follows the hand exactly; a drag across the stage is the whole sequence once.
- **Let go while moving:** it carries on at the hand's speed and slows as a scrolled page does: in proportion to its speed while fast
  (to a third every 320 ms), then at a steady 500 pictures a second each second, so it stops in a finite time. With one picture a step,
  a stop that creeps shows its last pictures one at a time, which reads as stutter.
- **Arrow keys:** 8 pictures a press, 30 with Shift.

## The pictures

`f/<size>/<n>.webp`, n from 1 to 360. Each is the page's previous frame (`rover/N.jpg`, 1536x1152; the original renders are not in
this repository) cut to one box, the same for all, so they line up.

| folder | picture | as wide as a whole frame of | used |
|---|---|---|---|
| `f/s` | 625x600 | 800 | first, for every picture |
| `f/m` | 900x864 | 1152 | the working size on phones |
| `f/l` | 1200x1152 | 1536 | the working size on larger screens: the previous frames' own pixels, not resized |

Against the previous frames the `f/l` pictures measure 46 to 52 dB. The previous JPEGs are in this branch's history
(`git show 77fadd6:rover/1.jpg`).

## Changing it

Edit `tools/template.html`, then `python3 tools/build.py` (needs Pillow) to write `index.html`. `tools/encode.py <folder of N.jpg> .`
remakes `f/` from a set of frames.

Checked in headless Chrome only. Not checked in Safari or on a phone.
