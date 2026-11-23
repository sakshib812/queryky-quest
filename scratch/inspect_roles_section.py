with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_roles = text.find('id="roles"')
idx_next = text.find('id="stats"', idx_roles)
print(text[idx_roles:idx_next])

