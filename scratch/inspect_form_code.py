with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx_form = text.find('id="contact"')
idx_form_end = text.find('</section>', idx_form)
print('Form starts at:', idx_form)
print('Form section ends at:', idx_form_end)
print(text[idx_form:idx_form+2500])

