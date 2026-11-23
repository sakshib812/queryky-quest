with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="hero"')
print('id="hero" found at:', idx)
if idx != -1:
    print(text[idx-50:idx+400])

# Check how many times id="hero" appears
matches = [m.start() for m in re.finditer(r'id="hero"', text)] if 're' in locals() else []
import re
matches = [m.start() for m in re.finditer(r'id="hero"', text)]
print('Total occurrences of id="hero":', len(matches))
for m in matches:
    print(f'At {m}:', text[m-30:m+60])

