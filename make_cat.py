#!/usr/bin/env python3
"""Draw one endearing picture of a kitten wedged in a cardboard box.

A chubby ginger kitten sits in an open cardboard box on a warm cream
background, caught mid-yawn with one paw over the box edge. The drawing
is built only from Pillow shapes, so running it twice writes the exact
same PNG bytes every time.
"""

from PIL import Image, ImageDraw

SIZE = 1024
OUT = "entry.png"

# Palette: warm cream room, kraft cardboard, ginger fur.
CREAM = (250, 238, 214)
CREAM_DARK = (238, 220, 188)
KRAFT = (196, 148, 96)
KRAFT_DARK = (172, 124, 74)
KRAFT_LIGHT = (214, 172, 118)
GINGER = (232, 146, 74)
GINGER_DARK = (206, 116, 48)
GINGER_LIGHT = (246, 178, 110)
WHITE = (255, 252, 246)
PINK = (240, 150, 150)
PINK_DARK = (214, 110, 110)
BROWN = (92, 60, 32)
INK = (58, 40, 26)


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def main():
    img = Image.new("RGB", (SIZE, SIZE), CREAM)
    d = ImageDraw.Draw(img)

    # Soft floor shadow and a round rug under the box.
    ellipse(d, [212, 868, 812, 956], fill=CREAM_DARK)
    ellipse(d, [252, 838, 772, 928], fill=(244, 214, 178))

    # Cardboard box: front face, side flap, top flaps open.
    d.polygon([(300, 560), (724, 560), (700, 900), (324, 900)], fill=KRAFT)
    d.polygon([(300, 560), (724, 560), (700, 900), (324, 900)],
              outline=KRAFT_DARK, width=4)
    # Left top flap folded out.
    d.polygon([(300, 560), (196, 500), (216, 640), (318, 640)], fill=KRAFT_LIGHT)
    d.polygon([(300, 560), (196, 500), (216, 640), (318, 640)],
              outline=KRAFT_DARK, width=4)
    # Right top flap folded out.
    d.polygon([(724, 560), (828, 500), (808, 640), (706, 640)], fill=KRAFT_LIGHT)
    d.polygon([(724, 560), (828, 500), (808, 640), (706, 640)],
              outline=KRAFT_DARK, width=4)
    # Tape strip down the front.
    d.rectangle([496, 560, 528, 900], fill=(226, 196, 140))
    d.line([496, 560, 496, 900], fill=KRAFT_DARK, width=3)
    d.line([528, 560, 528, 900], fill=KRAFT_DARK, width=3)
    # A small heart stamped on the box.
    d.ellipse([452, 700, 478, 726], fill=PINK_DARK)
    d.ellipse([496, 700, 522, 726], fill=PINK_DARK)
    d.polygon([(450, 716), (524, 716), (487, 762)], fill=PINK_DARK)

    # Kitten body rising out of the box.
    ellipse(d, [392, 470, 632, 700], fill=GINGER)
    # Belly patch.
    ellipse(d, [440, 560, 584, 700], fill=GINGER_LIGHT)
    # Back stripes.
    for x0 in (410, 470, 540, 600):
        d.arc([x0, 470, x0 + 60, 620], start=200, end=340,
              fill=GINGER_DARK, width=12)

    # Tail curling up on the right, over the box edge.
    d.arc([600, 380, 760, 620], start=300, end=90,
          fill=GINGER, width=58)
    d.arc([600, 380, 760, 620], start=300, end=90,
          fill=GINGER_DARK, width=58)
    # Tail tip, tucked against the arc end so it reads as one tail.
    ellipse(d, [668, 380, 716, 428], fill=GINGER_LIGHT)

    # Head.
    ellipse(d, [372, 300, 652, 540], fill=GINGER)
    # Ears.
    d.polygon([(398, 330), (420, 218), (486, 300)], fill=GINGER)
    d.polygon([(398, 330), (420, 218), (486, 300)], outline=GINGER_DARK, width=4)
    d.polygon([(626, 330), (604, 218), (538, 300)], fill=GINGER)
    d.polygon([(626, 330), (604, 218), (538, 300)], outline=GINGER_DARK, width=4)
    d.polygon([(418, 310), (430, 248), (466, 296)], fill=PINK)
    d.polygon([(606, 310), (594, 248), (558, 296)], fill=PINK)
    # Forehead stripes.
    for x0 in (462, 492, 522):
        d.line([x0, 306, x0 + 6, 344], fill=GINGER_DARK, width=10)
    # Cheek fur tufts.
    d.polygon([(372, 470), (398, 452), (392, 490)], fill=GINGER_LIGHT)
    d.polygon([(652, 470), (626, 452), (632, 490)], fill=GINGER_LIGHT)

    # Closed happy eyes (upward curves) and a wide mid-yawn mouth.
    d.arc([412, 400, 472, 452], start=200, end=340, fill=INK, width=8)
    d.arc([552, 400, 612, 452], start=200, end=340, fill=INK, width=8)
    # Nose.
    d.polygon([(496, 452), (528, 452), (512, 470)], fill=PINK_DARK)
    # Yawn: open oval mouth with tongue.
    ellipse(d, [478, 472, 546, 522], fill=(122, 52, 44))
    ellipse(d, [492, 496, 532, 522], fill=PINK)
    # Whiskers.
    for y0, y1 in ((452, 440), (468, 468), (484, 496)):
        d.line([392, y0, 462, y1], fill=(120, 90, 60), width=4)
        d.line([632, y0, 562, y1], fill=(120, 90, 60), width=4)

    # One paw draped over the front edge of the box.
    ellipse(d, [440, 640, 520, 716], fill=GINGER)
    ellipse(d, [452, 690, 508, 716], fill=GINGER_LIGHT)
    d.line([472, 692, 472, 712], fill=GINGER_DARK, width=4)
    d.line([492, 692, 492, 712], fill=GINGER_DARK, width=4)
    # Second paw peeking over the edge.
    ellipse(d, [580, 660, 640, 720], fill=GINGER)
    ellipse(d, [592, 696, 628, 720], fill=GINGER_LIGHT)

    # A few floating dust motes for warmth.
    for cx, cy, r in ((180, 220, 7), (860, 260, 6), (820, 150, 8),
                      (150, 420, 5), (880, 470, 6)):
        ellipse(d, [cx - r, cy - r, cx + r, cy + r], fill=(244, 226, 190))

    img.save(OUT, "PNG")
    print(f"wrote {OUT} {img.size} {len(open(OUT, 'rb').read())} bytes")


if __name__ == "__main__":
    main()
