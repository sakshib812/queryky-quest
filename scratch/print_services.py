with open('js/app.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx_start = text.find('$scope.services = [')
idx_end = text.find('];', idx_start)
print(text[idx_start:idx_end+2])

