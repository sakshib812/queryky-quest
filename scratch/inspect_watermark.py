import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's inspect the watermark position on active-216.webp
# In image 3, where is . hubble?
# It's at bottom right
im = Image.open(f'{src_dir}/active-216.webp')
w, h = im.size
print('Active-216 size:', w, h)

# Let's inspect bottom right 200x80 pixels
br = im.crop((w - 200, h - 80, w, h))
br.save('scratch/watermark_amazon_raw.png')

# Let's see what the background color around the watermark is
# The navy card is uniform or subtle gradient
bg_color = im.getpixel((w - 210, h - 40))
print('Background color near watermark:', bg_color)

