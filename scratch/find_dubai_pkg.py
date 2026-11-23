with open('data/travelPackages.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'\{\s*id:\s*"[^"]+",[\s\S]*?destination:\s*"Dubai"[\s\S]*?\}', text)
for m in matches:
    print(m)

