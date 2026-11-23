from PIL import Image

# Let's inspect the width and height of letters in active-229 and active-235
im229 = Image.open('offers.myhubble.money-assets/images/active-229.webp').convert('RGB')
im235 = Image.open('offers.myhubble.money-assets/images/active-235.webp').convert('RGB')

# Let's print out what colors exist
import numpy as np
arr229 = np.array(im229)
arr235 = np.array(im235)

print('229 shape:', arr229.shape, 'unique colors:', len(np.unique(arr229.reshape(-1, 3), axis=0)))
print('235 shape:', arr235.shape, 'unique colors:', len(np.unique(arr235.reshape(-1, 3), axis=0)))

# In active-230 card:
im230 = Image.open('scratch/card_230_full.png').convert('RGB')
arr230 = np.array(im230)
print('230 card mean RGB:', arr230.mean(axis=(0,1)))

# In active-236 card:
im236 = Image.open('scratch/card_236_full.png').convert('RGB')
arr236 = np.array(im236)
print('236 card mean RGB:', arr236.mean(axis=(0,1)))

