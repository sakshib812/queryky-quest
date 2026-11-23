with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
sections = re.findall(r'<section[^>]+>', text)
for s in sections:
    print(s)

