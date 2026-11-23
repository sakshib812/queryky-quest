with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_travel = text.find('id="travel-teaser"')
idx_gc = text.find('id="gift-cards-teaser"')
idx_why = text.find('id="why-partner"')

print('=== TRAVEL TEASER ===')
print(text[idx_travel:idx_gc])

print('=== GIFT CARDS TEASER ===')
print(text[idx_gc:idx_why])

