with open('js/app.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("First 25 lines of js/app.js:")
print(''.join(lines[:25]))

print("Last 45 lines of js/app.js:")
print(''.join(lines[-45:]))

