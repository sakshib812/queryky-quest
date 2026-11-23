with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
talk_hero = re.findall(r'scrollToAnchor\([\'"]hero[\'"]', c)
talk_contact = re.findall(r'scrollToAnchor\([\'"]contact[\'"]', c)

print('scrollToAnchor("hero") count:', len(talk_hero))
print('scrollToAnchor("contact") count:', len(talk_contact))
print('Has HeroVisualController in index.html:', 'HeroVisualController' in c)
print('Has home-contact-section in index.html:', 'home-contact-section' in c)

