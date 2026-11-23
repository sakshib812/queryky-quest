with open('css/style.css', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if '.ticker-chip-themed' in l:
        print(''.join(lines[i:i+40]))
        break

