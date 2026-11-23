with open('views/home.html', 'r', encoding='utf-8') as f:
    home_c = f.read()

start_hv = home_c.find('<div class="hero-visual-col"')
end_hv = home_c.find('</div>\n    </div>\n  </div>', start_hv)
hv_markup = home_c[start_hv:end_hv + 6]

markup_bytes = len(hv_markup.encode('utf-8'))
print(f"HeroVisual HTML/SVG size: {markup_bytes} bytes ({markup_bytes / 1024:.2f} KB)")

with open('css/style.css', 'r', encoding='utf-8') as f:
    css_c = f.read()

start_css = css_c.find('/* 2. HeroVisual Component Styles */')
end_css = css_c.find('/* 5. Bottom Contact Section */')
hv_css = css_c[start_css:end_css]
css_bytes = len(hv_css.encode('utf-8'))
print(f"HeroVisual CSS size: {css_bytes} bytes ({css_bytes / 1024:.2f} KB)")

with open('js/app.js', 'r', encoding='utf-8') as f:
    js_c = f.read()

start_js = js_c.find("app.controller('HeroVisualController'")
hv_js = js_c[start_js:]
js_bytes = len(hv_js.encode('utf-8'))
print(f"HeroVisual JS size: {js_bytes} bytes ({js_bytes / 1024:.2f} KB)")

total_bytes = markup_bytes + css_bytes + js_bytes
print(f"Total HeroVisual component size: {total_bytes} bytes ({total_bytes / 1024:.2f} KB)")
print(f"Is SVG+HTML+CSS under 20KB budget: {(markup_bytes + css_bytes) / 1024:.2f} KB < 20KB: {(markup_bytes + css_bytes) < 20480}")
print(f"Is total bundle increase under 25KB: {total_bytes / 1024:.2f} KB < 25KB: {total_bytes < 25600}")
