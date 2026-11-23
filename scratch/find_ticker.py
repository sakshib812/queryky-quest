with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('WHO CAN PARTNER')
if idx != -1:
    print(text[idx-200:idx+1500])
else:
    print('Not found with WHO CAN PARTNER, searching for partner-ticker...')
    idx2 = text.find('partner-ticker')
    if idx2 != -1:
        print(text[idx2-100:idx2+1200])

