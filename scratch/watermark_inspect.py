import os
from PIL import Image
import numpy as np

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's inspect where . hubble is located
# The image size is (715, 418)
# Typically . hubble is in bottom right: x from ~520 to 680, y from ~350 to 395
for c in cards:
    p = os.path.join(src_dir, f'active-{c}.webp')
    im = Image.open(p).convert('RGBA')
    w, h = im.size
    print(f'Card {c}: {w}x{h}')

