import re

# 1. Optimize views/home.html HeroVisual SVG
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_c = f.read()

start_marker = '<!-- Right Column: HeroVisual Hand-Crafted Illustration -->'
end_marker = '</div>\n    </div>\n  </div>\n</section>'

start_idx = home_c.find(start_marker)
end_idx = home_c.find(end_marker, start_idx)

hero_visual_block = home_c[start_idx:end_idx]

# Remove HTML/SVG comments inside hero_visual_block
cleaned_block = re.sub(r'<!--.*?-->', '', hero_visual_block, flags=re.DOTALL)
# Normalize spacing while keeping readability
cleaned_block = re.sub(r'[ \t]+', ' ', cleaned_block)
cleaned_block = re.sub(r'\s*\n\s*', '\n', cleaned_block)
cleaned_block = '      <!-- Right Column: HeroVisual Hand-Crafted Illustration -->\n      ' + cleaned_block.strip() + '\n    '

home_c = home_c[:start_idx] + cleaned_block + home_c[end_idx:]

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_c)

print(f"Cleaned home.html HeroVisual block: {len(cleaned_block.encode('utf-8'))} bytes")

# 2. Optimize CSS for HeroVisual in css/style.css
with open('css/style.css', 'r', encoding='utf-8') as f:
    css_c = f.read()

start_css_marker = '/* 2. HeroVisual Container */'
end_css_marker = '/* 5. Bottom Contact Section */'

start_css_idx = css_c.find(start_css_marker)
end_css_idx = css_c.find(end_css_marker)

hv_css_block = css_c[start_css_idx:end_css_idx]

# Clean CSS comments and excess whitespace
cleaned_css = re.sub(r'/\*.*?\*/', '', hv_css_block, flags=re.DOTALL)
cleaned_css = re.sub(r'\s+', ' ', cleaned_css)
cleaned_css = cleaned_css.replace(' { ', '{').replace(' } ', '}').replace('; ', ';').replace(': ', ':')
cleaned_css = '/* 2. HeroVisual Component Styles */\n' + cleaned_css.strip() + '\n\n'

css_c = css_c[:start_css_idx] + cleaned_css + css_c[end_css_idx:]

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css_c)

print(f"Cleaned HeroVisual CSS block: {len(cleaned_css.encode('utf-8'))} bytes")

# 3. Clean JS for HeroVisualController in js/app.js
with open('js/app.js', 'r', encoding='utf-8') as f:
    js_c = f.read()

start_js_marker = "// HERO VISUAL CONTROLLER"
start_js_idx = js_c.find(start_js_marker)
sec_start = js_c.rfind('// =================', 0, start_js_idx)

hv_js_block = js_c[sec_start:]

cleaned_js = re.sub(r'/\*.*?\*/', '', hv_js_block, flags=re.DOTALL)
# Remove single line comments
lines = [l for l in cleaned_js.split('\n') if not l.strip().startswith('//')]
cleaned_js = '\n'.join(lines)
# Compact whitespace
cleaned_js = re.sub(r'[ \t]+', ' ', cleaned_js)
cleaned_js = '\n  // HeroVisualController\n' + cleaned_js.strip()

js_c = js_c[:sec_start] + cleaned_js

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(js_c)

print(f"Cleaned HeroVisual JS block: {len(cleaned_js.encode('utf-8'))} bytes")

