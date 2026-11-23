import os
from PIL import Image
import numpy as np

src_dir = 'offers.myhubble.money-assets/images'
all_files = sorted(os.listdir(src_dir))

print(f'Checking all {len(all_files)} files in {src_dir}...')

# Let's inspect all files that have aspect ratio between 1.2 and 2.0 (standard card aspect ratio is ~ 1.58)
card_candidates = []
for f in all_files:
    if f.endswith(('.webp', '.png', '.jpg')):
        p = os.path.join(src_dir, f)
        try:
            im = Image.open(p)
            w, h = im.size
            ratio = w / h
            # Card aspect ratio is typically ~ 1.4 to 1.8
            if 1.3 < ratio < 1.9:
                card_candidates.append((f, im.size, ratio))
        except:
            pass

print(f'Candidates with ratio 1.3 - 1.9: {len(card_candidates)}')
for f, sz, r in card_candidates:
    print(f'{f:25} {sz} ratio={r:.2f}')

