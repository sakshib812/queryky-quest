import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
brands = [
    ('201', 'active-201.webp', 'active-202.webp', None),
    ('IKEA', 'active-209.webp', 'active-210.webp', 'active-211.webp'),
    ('Amazon', 'active-214.webp', 'active-215.webp', 'active-216.webp'),
    ('217', 'active-217.webp', 'active-218.webp', 'active-219.webp'),
    ('228', 'active-228.webp', 'active-229.webp', 'active-230.webp'),
    ('Zomato', 'active-231.webp', 'active-232.webp', 'active-233.webp'),
    ('234', 'active-234.webp', 'active-235.webp', 'active-236.webp'),
    ('RedBus', 'active-249.webp', 'active-250.webp', 'active-251.webp')
]

for name, sq, lg, vc in brands:
    print(f'=== {name} ===')
    for item in [sq, lg, vc]:
        if item and os.path.exists(os.path.join(src_dir, item)):
            im = Image.open(os.path.join(src_dir, item))
            print(f'  {item}: {im.size} mode={im.mode}')

