import os
import shutil
from PIL import Image

BASE_DIR = r"C:\Users\vaish\OneDrive\Desktop\Travel_GC"
PUB_TRAVEL = os.path.join(BASE_DIR, "public", "travel")
PUB_GIFTCARDS = os.path.join(BASE_DIR, "public", "giftcards")

os.makedirs(PUB_TRAVEL, exist_ok=True)
os.makedirs(PUB_GIFTCARDS, exist_ok=True)

# 1. Travel images mapping
travel_copies = [
    ("travel_images/dubai.jpg", "dubai-city-desert.jpg"),
    ("travel_images/abu-dhabi.jpg", "dubai-abu-dhabi.jpg"),
    ("travel_images/bangkok.jpg", "bangkok-pattaya.jpg"),
    ("travel_images/phuket.jpg", "phuket-krabi.jpg"),
    ("travel_images/bali.jpg", "bali-island-escape.jpg"),
    ("travel_images/kashmir.jpg", "kashmir-paradise.jpg"),
    ("travel_images/gulmarg.jpg", "srinagar-gulmarg.jpg"),
    ("travel_images/goa-beach.jpg", "goa-beach-escape.jpg"),
    ("travel_images/goa-family.jpg", "goa-family.jpg"),
]

print("--- COPYING TRAVEL IMAGES ---")
for src_rel, dest_fname in travel_copies:
    src_full = os.path.join(BASE_DIR, src_rel)
    dest_full = os.path.join(PUB_TRAVEL, dest_fname)
    shutil.copyfile(src_full, dest_full)
    with Image.open(dest_full) as im:
        print(f"Copied {src_rel} -> public/travel/{dest_fname} ({im.size[0]}x{im.size[1]})")

# 2. Gift card images mapping
giftcard_copies = [
    ("offers.myhubble.money-assets/images/active-179.webp", "amazon.webp"),
    ("offers.myhubble.money-assets/images/active-180.webp", "flipkart.webp"),
    ("offers.myhubble.money-assets/images/active-82.webp", "swiggy-instamart.webp"),
    ("offers.myhubble.money-assets/images/active-29.webp", "redbus.webp"),
    ("offers.myhubble.money-assets/images/active-105.webp", "uber.webp"),
    ("offers.myhubble.money-assets/images/active-4.webp", "cleartrip.webp"),
    ("offers.myhubble.money-assets/images/active-231.webp", "zomato.webp"), # Square 696x696, no watermark
    ("offers.myhubble.money-assets/images/active-209.webp", "ikea.webp"),   # Square 696x696, no watermark
    ("offers.myhubble.money-assets/images/active-80.webp", "starbucks.webp"),
]

print("\n--- COPYING GIFTCARD IMAGES ---")
for src_rel, dest_fname in giftcard_copies:
    src_full = os.path.join(BASE_DIR, src_rel)
    dest_full = os.path.join(PUB_GIFTCARDS, dest_fname)
    shutil.copyfile(src_full, dest_full)
    with Image.open(dest_full) as im:
        print(f"Copied {src_rel} -> public/giftcards/{dest_fname} ({im.size[0]}x{im.size[1]}, ratio={round(im.size[0]/im.size[1], 3)})")

# Blinkit has no file -> will use plain dashed fallback tile
print("\nBlinkit: No file found -> fallback tile")

