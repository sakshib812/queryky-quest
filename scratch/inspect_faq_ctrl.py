with open('js/app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'FaqController' in l:
        print(''.join(lines[i:i+35]))
        break

