with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_how = text.find('id="how-we-work"')
idx_docs = text.find('id="documents"')
idx_stats = text.find('id="stats"')

print('=== HOW WE WORK HEADER ===')
print(text[idx_how:idx_how+400])

print('=== DOCUMENTS / ONBOARDING HEADER ===')
print(text[idx_docs:idx_docs+400])

