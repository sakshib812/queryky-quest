from PIL import Image

def ascii_art(path, width=40):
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

print("BL 230:")
print(ascii_art('scratch/bl_230.png', 40))

print("BL 236:")
print(ascii_art('scratch/bl_236.png', 40))

