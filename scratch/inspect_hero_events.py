with open('js/app.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('HeroContactController')
idx_end = text.find('app.controller(\'', idx + 20)
print(text[idx+1200:idx_end])

