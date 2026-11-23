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

logos = [
    'active-202.webp',
    'active-210.webp',
    'active-215.webp',
    'active-218.webp',
    'active-229.webp',
    'active-232.webp',
    'active-235.webp',
    'active-250.webp'
]

for l in logos:
    print(f"================ {l} ================")
    try:
        print(ascii_art(f"offers.myhubble.money-assets/images/{l}", width=60))
    except Exception as e:
        print(e)

