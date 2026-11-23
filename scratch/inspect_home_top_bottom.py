with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

lines = text.splitlines()
print('=== TOP 80 LINES OF HOME.HTML ===')
for i, l in enumerate(lines[:80]):
    print(f'{i+1}: {l}')

print('\n=== LAST 80 LINES OF HOME.HTML ===')
for i, l in enumerate(lines[-80:]):
    print(f'{len(lines)-80+i+1}: {l}')

