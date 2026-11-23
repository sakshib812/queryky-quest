import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's save a crop of bottom-left and center of each card
for c in cards:
    im = Image.open(f'{src_dir}/active-{c}.webp')
    # Save a 400x200 crop from bottom-left
    bl = im.crop((10, 250, 420, 410))
    bl.save(f'scratch/card_{c}_brand_area.png')
    # Save a 300x120 crop from bottom-right (watermark area)
    br = im.crop((450, 320, 705, 410))
    br.save(f'scratch/card_{c}_watermark_area.png')
    print(f'Saved crops for card {c}')

# Also let's check what other cards exist in offers.myhubble.money-assets
# Could there be voucher cards among other numbers?
# Let's search all images for size or aspect ratio or watermark!

