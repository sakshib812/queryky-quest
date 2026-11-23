from PIL import Image

im230 = Image.open('offers.myhubble.money-assets/images/active-230.webp')
# Crop logo from active-230
logo230 = im230.crop((30, 320, 250, 395))
logo230.save('scratch/logo230_crop.png')

im236 = Image.open('offers.myhubble.money-assets/images/active-236.webp')
# Crop logo from active-236
logo236 = im236.crop((30, 320, 250, 395))
logo236.save('scratch/logo236_crop.png')

im219 = Image.open('offers.myhubble.money-assets/images/active-219.webp')
logo219 = im219.crop((30, 320, 250, 395))
logo219.save('scratch/logo219_crop.png')

print('Saved logo crops')

