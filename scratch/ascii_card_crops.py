from PIL import Image

def ascii_art(path, width=50):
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

cards = [211, 216, 219, 230, 233, 236]
for c in cards:
    print(f"================ CARD {c} BRAND AREA ================")
    print(ascii_art(f'scratch/card_{c}_brand_area.png', width=50))
    print(f"================ CARD {c} WATERMARK AREA ================")
    print(ascii_art(f'scratch/card_{c}_watermark_area.png', width=50))

