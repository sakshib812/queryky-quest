with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

start_tiles = c.find('<g class="hv-tiles-group">')
print(c[start_tiles:start_tiles + 3000])

