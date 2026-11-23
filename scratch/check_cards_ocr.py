import os
from PIL import Image
import pytesseract

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

for c in cards:
    p = os.path.join(src_dir, f'active-{c}.webp')
    im = Image.open(p)
    text = pytesseract.image_to_string(im).strip()
    clean_text = ' '.join(text.split())
    print(f'Card active-{c}.webp: "{clean_text}"')

logos = [210, 215, 218, 229, 232, 235]
for l in logos:
    p = os.path.join(src_dir, f'active-{l}.webp')
    im = Image.open(p)
    text = pytesseract.image_to_string(im).strip()
    clean_text = ' '.join(text.split())
    print(f'Logo active-{l}.webp: "{clean_text}"')

