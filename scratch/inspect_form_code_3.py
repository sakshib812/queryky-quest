with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_form = text.find('id="contact"')
idx_end = text.find('</section>', idx_form)
form_block = text[idx_form:idx_end]
print('Form block total length:', len(form_block))
print(form_block[6000:])

