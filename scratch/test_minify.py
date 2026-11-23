import re

# Let's inspect the SVG markup
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_c = f.read()

start_hv = home_c.find('<div class="hero-visual-col"')
end_hv = home_c.find('</div>\n      </div>', start_hv)
hv_markup = home_c[start_hv:end_hv + 12]

# Let's see how we can streamline the SVG markup:
# 1. Remove XML/HTML comments from the inline SVG
cleaned_svg = re.sub(r'<!--.*?-->', '', hv_markup, flags=re.DOTALL)
# 2. Collapse excess whitespace
cleaned_svg = re.sub(r'\s+', ' ', cleaned_svg)
cleaned_svg = re.sub(r'> <', '><', cleaned_svg)

print(f"Cleaned SVG size: {len(cleaned_svg.encode('utf-8'))} bytes ({len(cleaned_svg.encode('utf-8'))/1024:.2f} KB)")

