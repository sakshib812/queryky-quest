with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_travel = text.find('id="travel"')
print('=== TRAVEL TEASER ===')
print(text[idx_travel:idx_travel+1000])

idx_gc = text.find('id="gift-cards"')
print('=== GIFT CARDS TEASER ===')
print(text[idx_gc:idx_gc+1400])

