import os
from PIL import Image

src_path = r'C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\.user_uploaded\media_1795261778647_4911f580.jpg'
img = Image.open(src_path).convert('RGBA')

# Convert pure/near white background to transparent
datas = img.getdata()
new_data = []
for item in datas:
    # item is (r, g, b, a)
    # Check if near white
    r, g, b, a = item
    if r > 245 and g > 245 and b > 245:
        new_data.append((255, 255, 255, 0))
    elif r > 230 and g > 230 and b > 230:
        # Smooth alpha edge
        alpha = int((255 - max(r, g, b)) / 25 * 255)
        new_data.append((r, g, b, alpha))
    else:
        new_data.append(item)

img.putdata(new_data)

# Trim transparent bounding box
bbox = img.getbbox()
if bbox:
    img = img.crop(bbox)

# Add small padding
padded = Image.new('RGBA', (img.width + 20, img.height + 10), (0, 0, 0, 0))
padded.paste(img, (10, 5))

# Save logo for light background
os.makedirs('images', exist_ok=True)
os.makedirs('public/images', exist_ok=True)

padded.save('images/quirky-quest-logo.png', 'PNG')
padded.save('public/images/quirky-quest-logo.png', 'PNG')
print(f"Saved quirky-quest-logo.png: size={padded.size}")

# Generate white logo for dark footer:
# Keep purple icon, turn dark text 'Quirky Quest' into white
white_img = padded.copy()
w_data = []
# Find dividing line between Q icon and Quirky Quest text:
# Q icon is on left, text is on right
for x in range(white_img.width):
    for y in range(white_img.height):
        r, g, b, a = white_img.getpixel((x, y))
        if a > 20:
            # If it's the dark wordmark text (dark navy/purple)
            if r < 70 and g < 60 and b < 100:
                white_img.putpixel((x, y), (255, 255, 255, a))

white_img.save('images/quirky-quest-logo-white.png', 'PNG')
white_img.save('public/images/quirky-quest-logo-white.png', 'PNG')
print(f"Saved quirky-quest-logo-white.png: size={white_img.size}")

