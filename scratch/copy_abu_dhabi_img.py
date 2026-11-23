import shutil
from PIL import Image

src = r'C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/.user_uploaded/media_1795256910012_8a3133ca.jpg'
dest1 = 'public/travel/dubai-abu-dhabi.jpg'
dest2 = 'travel_images/abu-dhabi.jpg'

im = Image.open(src)
print('Source image size:', im.size, im.format)

# Save as optimized JPEG
im.convert('RGB').save(dest1, 'JPEG', quality=95)
im.convert('RGB').save(dest2, 'JPEG', quality=95)

print(f'Successfully copied to {dest1} and {dest2}')

