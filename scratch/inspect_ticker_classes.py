with open('css/style.css', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'ticker-track-left' in l or 'chip-theme' in l:
        print(''.join(lines[max(0, i-2):min(len(lines), i+35)]))
        break

