import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's save each card without watermark or inspect them
for c in cards:
    im = Image.open(f'{src_dir}/active-{c}.webp')
    print(f'Card {c}: size={im.size}')

# Let's also check all files in offers.myhubble.money-assets
# Could there be SVGs or other assets?
svg_dir = 'offers.myhubble.money-assets/svg'
if os.path.exists(svg_dir):
    print('SVGs:', os.listdir(svg_dir))

