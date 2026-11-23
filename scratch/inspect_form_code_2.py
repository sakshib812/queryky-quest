with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_form = text.find('id="contact"')
idx_end = text.find('</section>', idx_form)
form_block = text[idx_form:idx_end]
print(form_block[2400:6000])

