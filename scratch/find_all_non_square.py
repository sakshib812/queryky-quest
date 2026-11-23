import os
from PIL import Image

src = 'offers.myhubble.money-assets/images'
files = os.listdir(src)

# Let's inspect all files that are NOT square and NOT tiny logo (176x80)
other_files = []
for f in files:
    try:
        im = Image.open(os.path.join(src, f))
        w, h = im.size
        # exclude square
        if abs(w - h) > 20 and w > 150 and h > 100:
            other_files.append((f, im.size, w/h))
    except:
        pass

print(f'Found {len(other_files)} non-square images:')
for f, s, r in sorted(other_files, key=lambda x: -x[1][0]):
    print(f'{f:30} {s} ratio={r:.2f}')

