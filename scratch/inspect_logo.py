with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines[:100]):
    if 'logo' in l.lower() or 'lavira' in l.lower():
        print(f"Line {i+1}: {l.strip()}")

