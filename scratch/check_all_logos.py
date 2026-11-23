from PIL import Image

def ascii_art(path, width=70):
    im = Image.open(path).convert('L')
    aspect_ratio = im.height / im.width
    height = int(aspect_ratio * width * 0.45)
    im = im.resize((width, height))
    pixels = im.getdata()
    chars = [" ", ".", ":", "-", "=", "+", "*", "#", "%", "@"]
    ascii_str = ""
    for i, pixel in enumerate(pixels):
        ascii_str += chars[pixel // 26]
        if (i + 1) % width == 0:
            ascii_str += "\n"
    return ascii_str

# Also check other logos in images:
import os
for f in sorted(os.listdir('offers.myhubble.money-assets/images')):
    if f.endswith('.webp'):
        im = Image.open('offers.myhubble.money-assets/images/' + f)
        if im.size in [(264, 120), (264, 121), (265, 120), (352, 160), (176, 80)]:
            print(f"=== {f} {im.size} ===")
            print(ascii_art('offers.myhubble.money-assets/images/' + f, width=50))

