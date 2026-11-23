from PIL import Image
import numpy as np

for num in [211, 216, 219, 230, 233, 236]:
    im = Image.open(f'offers.myhubble.money-assets/images/active-{num}.webp')
    print(f'=== active-{num}.webp ===')
    # Let us crop the bottom-left 300x100 where brand name is written
    bl = im.crop((20, 310, 320, 400))
    # Check non-background pixels
    # Save as png in scratch
    bl.save(f'scratch/bl_{num}.png')

# Also let's check active-180 (Flipkart), active-80 (Starbucks), active-82 (Swiggy), active-105 (Uber), active-4 (Cleartrip), active-29 (RedBus)
others = [179, 180, 80, 82, 105, 4, 29]
for num in others:
    p = f'offers.myhubble.money-assets/images/active-{num}.webp'
    im = Image.open(p)
    print(f'active-{num}: size={im.size}')

