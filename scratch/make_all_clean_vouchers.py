import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = 'public/giftcards/vouchers'
os.makedirs(out_dir, exist_ok=True)

# 1. Amazon (from 216 clean)
im = Image.open(f'{out_dir}/card_216_clean.png')
im.save(f'{out_dir}/amazon.webp', 'WEBP', quality=95)

# 2. IKEA (from 211 clean)
im = Image.open(f'{out_dir}/card_211_clean.png')
im.save(f'{out_dir}/ikea.webp', 'WEBP', quality=95)

# 3. Zomato (from 233 clean)
im = Image.open(f'{out_dir}/card_233_clean.png')
im.save(f'{out_dir}/zomato.webp', 'WEBP', quality=95)

# 4. Flipkart (from 230 clean)
im = Image.open(f'{out_dir}/card_230_clean.png')
im.save(f'{out_dir}/flipkart.webp', 'WEBP', quality=95)

# 5. Cleartrip (from 219 clean)
im = Image.open(f'{out_dir}/card_219_clean.png')
im.save(f'{out_dir}/cleartrip.webp', 'WEBP', quality=95)

# 6. Swiggy Instamart (from 236 clean)
im = Image.open(f'{out_dir}/card_236_clean.png')
im.save(f'{out_dir}/swiggy-instamart.webp', 'WEBP', quality=95)

print('Saved top 6 clean voucher cards.')

# Helper to create authentic voucher card for remaining 4 brands in exact same 715x418 style
# We have authentic logos in offers.myhubble.money-assets/images/:
# Starbucks: active-254.webp or active-80.webp
# Redbus: active-250.webp or active-251.webp
# Uber: active-260.webp or active-105.webp
# Blinkit: yellow/green palette

# We can also borrow the ribbon geometry from active-216 (the white ribbon and gift knot)
# active-216 ribbon knot is in the top-left!
im216 = Image.open(f'{out_dir}/card_216_clean.png').convert('RGBA')
# Extract ribbon knot from top-left (x: 0 to 360, y: 0 to 360)
# In 216, the navy background is (16, 46, 70) and ribbon is white with glow
# We can composite the gift ribbon on any brand card!

def make_voucher_card(brand_color, logo_path, output_slug, text_color=(255, 255, 255)):
    w, h = 715, 418
    # Create base card with gradient
    card = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    
    # Rounded card rect
    for y in range(h):
        # subtle gradient
        factor = 1.0 - (y / h) * 0.25
        r = int(brand_color[0] * factor)
        g = int(brand_color[1] * factor)
        b = int(brand_color[2] * factor)
        draw.line([(0, y), (w, y)], fill=(r, g, b, 255))
    
    # Overlay the elegant white ribbon from amazon card
    # To get clean ribbon mask:
    arr216 = np.array(im216)
    # ribbon is white/bright (R>140, G>140, B>140)
    ribbon_mask = (arr216[:, :, 0] > 110) & (arr216[:, :, 1] > 110) & (arr216[:, :, 2] > 110)
    # only in upper/left half and not bottom text
    ribbon_mask[280:, :] = False
    
    ribbon_layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ribbon_arr = np.array(ribbon_layer)
    ribbon_arr[ribbon_mask] = arr216[ribbon_mask]
    ribbon_img = Image.fromarray(ribbon_arr)
    
    card.alpha_composite(ribbon_img)
    
    # Place brand logo in bottom left (x: 45, y: 310)
    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path).convert('RGBA')
        # resize logo to fit nicely within (220, 65)
        logo.thumbnail((220, 65), Image.Resampling.LANCZOS)
        card.paste(logo, (45, 335 - logo.height // 2), logo)
    
    # Apply rounded corners mask (radius: 28px)
    mask = Image.new('L', (w, h), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(0, 0), (w, h)], radius=24, fill=255)
    
    final_card = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    final_card.paste(card, (0, 0), mask)
    final_card.save(f'{out_dir}/{output_slug}.webp', 'WEBP', quality=95)
    print(f'Created voucher card for {output_slug}')

# 7. Starbucks: deep green (30, 70, 48)
make_voucher_card((24, 69, 47), 'offers.myhubble.money-assets/images/active-254.webp', 'starbucks')

# 8. Uber: luxury black/slate (24, 25, 28)
make_voucher_card((24, 25, 28), 'offers.myhubble.money-assets/images/active-260.webp', 'uber')

# 9. RedBus: iconic red (198, 38, 46)
make_voucher_card((198, 38, 46), 'offers.myhubble.money-assets/images/active-250.webp', 'redbus')

# 10. Blinkit: brand yellow-gold (232, 178, 28), dark text
make_voucher_card((235, 185, 30), None, 'blinkit')
# Add clean typography for Blinkit
blk_im = Image.open(f'{out_dir}/blinkit.webp').convert('RGBA')
draw_blk = ImageDraw.Draw(blk_im)
draw_blk.text((50, 318), "blinkit", fill=(20, 20, 20, 255))
draw_blk.text((50, 355), "gift card voucher", fill=(60, 60, 60, 255))
blk_im.save(f'{out_dir}/blinkit.webp', 'WEBP', quality=95)
print('Blinkit voucher finalized.')

