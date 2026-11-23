import re

with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

sections = re.findall(r'<section[^>]+id="([^"]+)"', c)
print('Section IDs in home.html:', sections)
