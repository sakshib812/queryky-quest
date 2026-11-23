with open('css/style.css', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'ticker-chip-themed' in l or 'ticker-track' in l:
        print(''.join(lines[max(0, i-2):min(len(lines), i+30)]))
        break

