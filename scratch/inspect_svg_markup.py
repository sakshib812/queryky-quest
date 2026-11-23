with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

start_svg = c.find('<svg class="hero-visual-svg"')
end_svg = c.find('</svg>', start_svg) + 6

print(c[start_svg:start_svg + 4000])

