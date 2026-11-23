from PIL import Image

# Let's save active-230 and active-236 with higher contrast so we can inspect them clearly
for num in [230, 236]:
    im = Image.open(f'offers.myhubble.money-assets/images/active-{num}.webp')
    im.save(f'scratch/card_{num}_full.png')
    print(f'Saved scratch/card_{num}_full.png')

