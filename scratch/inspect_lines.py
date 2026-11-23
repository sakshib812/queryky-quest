with open('index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for line_num in [233, 662]:
    print(f"=== Line {line_num} ===")
    print(''.join(lines[line_num-3:line_num+4]))

