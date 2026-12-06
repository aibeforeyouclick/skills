"""Small-size check for avatar/logo options: each image full + as a circle at the target size.

Usage: python -I circle_check.py <out.png> <img1> [<img2> ...] [--size 110]
Writes one sheet: top row the images (square-cropped, 300 px), bottom row the circle at --size px,
also shown 2x enlarged next to it so detail loss is visible.
"""
import sys
from PIL import Image, ImageDraw, ImageOps

args = sys.argv[1:]
size = 110
if "--size" in args:
    i = args.index("--size"); size = int(args[i + 1]); del args[i:i + 2]
if len(args) < 2:
    sys.exit(__doc__)
out, paths = args[0], args[1:]

big, pad = 300, 20
cell = max(big, size * 3 + 10) + pad
sheet = Image.new("RGB", (pad + cell * len(paths), pad + big + pad + size * 2 + pad), "#808080")
mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
for k, p in enumerate(paths):
    im = ImageOps.fit(Image.open(p).convert("RGB"), (big, big), Image.LANCZOS)   # centre square crop
    x = pad + k * cell
    sheet.paste(im, (x, pad))
    small = im.resize((size, size), Image.LANCZOS)
    sheet.paste(small, (x, pad + big + pad), mask)                               # true size
    zoom = small.resize((size * 2, size * 2), Image.NEAREST)
    sheet.paste(zoom, (x + size + 10, pad + big + pad), mask.resize((size * 2, size * 2)))
sheet.save(out)
print(out, sheet.size)
