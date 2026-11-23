import os
from PIL import Image
import numpy as np

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's crop the bottom right (x: 480 to 690, y: 340 to 400) for each card
for c in cards:
    p = os.path.join(src_dir, f'active-{c}.webp')
    im = Image.open(p).convert('RGB')
    crop = im.crop((500, 345, 685, 395))
    crop.save(f'scratch/wm_crop_{c}.png')
    print(f'Saved wm_crop_{c}.png')

