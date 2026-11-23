import os
import glob
from PIL import Image

exts = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".avif"}
root = r"C:\Users\vaish\OneDrive\Desktop\Travel_GC"

print("Scanning for all image files in project...")
all_images = []
for dirpath, dirnames, filenames in os.walk(root):
    # skip node_modules, .git, scratch/screenshots
    if any(skip in dirpath.lower() for skip in ["node_modules", ".git", "scratch\\screenshots", "scratch/screenshots"]):
        continue
    for f in filenames:
        ext = os.path.splitext(f)[1].lower()
        if ext in exts:
            full = os.path.join(dirpath, f)
            rel = os.path.relpath(full, root)
            all_images.append((full, rel, f, ext))

print(f"Total image files found: {len(all_images)}")

# Analyze each image
image_details = []
for full, rel, fname, ext in all_images:
    w, h, ratio = None, None, None
    if ext != ".svg":
        try:
            with Image.open(full) as im:
                w, h = im.size
                ratio = round(w / h, 3)
        except Exception as e:
            pass
    image_details.append({
        "full": full,
        "rel": rel,
        "filename": fname,
        "ext": ext,
        "w": w,
        "h": h,
        "ratio": ratio
    })

print("\n--- ALL IMAGES FOUND ---")
for item in sorted(image_details, key=lambda x: x["rel"]):
    print(f"{item['rel']} | {item['w']}x{item['h']} | ratio: {item['ratio']}")

# Check gift card brands
brands = [
    ("amazon", ["amazon"]),
    ("flipkart", ["flipkart"]),
    ("blinkit", ["blinkit", "blink-it", "blink_it", "grofers"]),
    ("swiggy", ["swiggy", "instamart", "swiggy-instamart"]),
    ("redbus", ["redbus", "red-bus"]),
    ("uber", ["uber"]),
    ("cleartrip", ["cleartrip", "clear-trip", "clear_trip"]),
    ("zomato", ["zomato"]),
    ("ikea", ["ikea"]),
    ("starbucks", ["starbucks"])
]

print("\n--- BRAND MATCHES ---")
for brand_name, keys in brands:
    matches = []
    for item in image_details:
        lower_name = item["rel"].lower()
        if any(k in lower_name for k in keys):
            matches.append(item)
    print(f"\nBrand: {brand_name.upper()} (keys: {keys})")
    if not matches:
        print("  NO MATCHES FOUND")
    for m in matches:
        print(f"  - {m['rel']} | {m['w']}x{m['h']} | ratio: {m['ratio']}")

# Check destination photos
destinations = [
    "dubai", "abu-dhabi", "abu dhabi", "bangkok", "pattaya",
    "phuket", "krabi", "thailand", "bali", "kashmir",
    "srinagar", "gulmarg", "goa"
]
print("\n--- DESTINATION MATCHES ---")
for dest in destinations:
    matches = []
    for item in image_details:
        lower_name = item["rel"].lower()
        if dest in lower_name:
            matches.append(item)
    print(f"Dest: {dest} -> {len(matches)} matches")
    for m in matches:
        print(f"  - {m['rel']} | {m['w']}x{m['h']} | ratio: {m['ratio']}")

