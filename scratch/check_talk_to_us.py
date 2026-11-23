with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Talk to us')
while idx != -1:
    print(text[idx-80:idx+80])
    idx = text.find('Talk to us', idx + 1)

