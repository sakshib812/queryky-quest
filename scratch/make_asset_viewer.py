import os
from PIL import Image

src_dir = 'offers.myhubble.money-assets/images'
files = [f for f in os.listdir(src_dir) if f.endswith('.webp')]

# Find all cards and logos
# Let's create an html file that displays the cards and logos
html = """<!DOCTYPE html>
<html>
<head>
<style>
body { font-family: sans-serif; background: #222; color: #fff; padding: 20px; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 15px; }
.card { background: #333; padding: 10px; border-radius: 8px; text-align: center; }
img { max-width: 100%; height: auto; border-radius: 4px; }
.name { font-size: 14px; margin-top: 6px; }
</style>
</head>
<body>
<h1>Voucher Cards and Logos</h1>
<div class="grid">
"""

interesting = [
    'active-211.webp', 'active-210.webp',
    'active-216.webp', 'active-215.webp',
    'active-219.webp', 'active-218.webp',
    'active-230.webp', 'active-229.webp',
    'active-233.webp', 'active-232.webp',
    'active-236.webp', 'active-235.webp',
    'active-179.webp', 'active-180.webp',
    'active-80.webp', 'active-82.webp',
    'active-105.webp', 'active-29.webp',
    'active-4.webp', 'active-206.webp',
    'active-207.webp', 'active-208.webp',
    'active-209.webp', 'active-223.webp',
    'active-225.webp', 'active-231.webp'
]

for f in interesting:
    p = os.path.join(src_dir, f)
    if os.path.exists(p):
        html += f"""
        <div class="card">
            <img src="../{p}">
            <div class="name">{f}</div>
        </div>
        """

html += """
</div>
</body>
</html>
"""

with open('scratch/view_assets.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Wrote scratch/view_assets.html')

