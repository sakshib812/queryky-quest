with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

hero_grid_start = c.find('<div class="hero-grid">')
hero_grid_end = c.find('</section>', hero_grid_start)

print(c[hero_grid_start:hero_grid_start + 1500])

