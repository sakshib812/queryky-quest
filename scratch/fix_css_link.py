with open('css/style.css', 'r', encoding='utf-8') as f:
    css_c = f.read()

# Replace display: block on .hv-tile-link
css_c = css_c.replace('.hv-tile-link{outline:none;cursor:pointer;display:block;}', '.hv-tile-link{outline:none;cursor:pointer;}')
css_c = css_c.replace('.hv-tile-link {\n  outline: none;\n  cursor: pointer;\n  display: block;\n}', '.hv-tile-link {\n  outline: none;\n  cursor: pointer;\n}')

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css_c)

print("Updated css/style.css successfully!")

