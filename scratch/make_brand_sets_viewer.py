import os

src_dir = 'offers.myhubble.money-assets/images'
items = [
    'active-201.webp', 'active-202.webp',
    'active-209.webp', 'active-210.webp', 'active-211.webp',
    'active-214.webp', 'active-215.webp', 'active-216.webp',
    'active-217.webp', 'active-218.webp', 'active-219.webp',
    'active-228.webp', 'active-229.webp', 'active-230.webp',
    'active-231.webp', 'active-232.webp', 'active-233.webp',
    'active-234.webp', 'active-235.webp', 'active-236.webp',
    'active-249.webp', 'active-250.webp', 'active-251.webp',
    # Also check other active images
    'active-179.webp', 'active-180.webp', 'active-80.webp', 'active-82.webp', 'active-105.webp', 'active-4.webp', 'active-29.webp'
]

html = """<!DOCTYPE html>
<html>
<head>
<style>
body { font-family: sans-serif; background: #1a1a1a; color: #fff; padding: 20px; }
.grid { display: flex; flex-wrap: wrap; gap: 20px; }
.card { background: #2a2a2a; padding: 12px; border-radius: 8px; width: 220px; text-align: center; }
img { max-width: 100%; height: auto; background: #fff; border-radius: 4px; }
.name { font-size: 13px; margin-top: 8px; color: #aaa; }
</style>
</head>
<body>
<h2>Brand Assets Inspector</h2>
<div class="grid">
"""

for f in items:
    p = f"offers.myhubble.money-assets/images/{f}"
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

with open('scratch/view_brand_sets.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Wrote scratch/view_brand_sets.html')

