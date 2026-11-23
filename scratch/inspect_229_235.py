import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
cards = [211, 216, 219, 230, 233, 236]

# Let's inspect the brand logos corresponding to each card:
# active-210 -> IKEA
# active-215 -> Amazon
# active-218 -> MMT (MakeMyTrip) -> active-219 is MakeMyTrip!
# active-229 -> What is active-229?
# active-232 -> Zomato -> active-233 is Zomato!
# active-235 -> What is active-235?

# Let's inspect active-229 and active-235 more closely
for num in [229, 230, 235, 236]:
    im = Image.open(f'{src_dir}/active-{num}.webp')
    print(f'active-{num}: size={im.size}')

