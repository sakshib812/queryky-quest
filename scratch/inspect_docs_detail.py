with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_docs = text.find('id="documents"')
print(text[idx_docs:idx_docs+600])

