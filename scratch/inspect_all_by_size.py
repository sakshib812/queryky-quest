import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
files = sorted(os.listdir(src_dir))

# Group files by size
by_size = {}
for f in files:
    try:
        im = Image.open(os.path.join(src_dir, f))
        by_size.setdefault(im.size, []).append(f)
    except:
        pass

for s, flist in sorted(by_size.items()):
    print(f'Size {s}: {len(flist)} files')
    if len(flist) <= 10:
        print('  ', flist)

