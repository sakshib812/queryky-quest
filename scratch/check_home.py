with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
contact_ids = re.findall(r'id=["\']contact["\']', c)
print('Count of id="contact":', len(contact_ids))

hero_contact_card_ids = re.findall(r'id=["\']hero-contact-card["\']', c)
print('Count of id="hero-contact-card":', len(hero_contact_card_ids))

print('Has HeroVisualController:', 'HeroVisualController' in c)
print('Has final-cta-band:', 'final-cta-band' in c)
print('Has hero-trust-row:', 'hero-trust-row' in c)
print('Has DIRECT ENQUIRY:', 'DIRECT ENQUIRY' in c)

