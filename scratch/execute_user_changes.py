import re

# 1. Update js/app.js
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Update scrollspy sections
app_js = app_js.replace(
    "var sections = ['faq', 'how-we-work', 'roles', 'services', 'hero'];",
    "var sections = ['faq', 'roles', 'services', 'hero'];"
)

# Rearrange services array
# Items to move: partner-support and analytics-reports
# Let's extract the exact blocks for partner-support and analytics-reports
pattern_partner = r'\{\s*id:\s*\'partner-support\',[\s\S]*?interest:\s*\'Payment services\',[\s\S]*?iconSvg:\s*\$sce\.trustAsHtml\([^\)]+\)\s*\},?'
pattern_analytics = r'\{\s*id:\s*\'analytics-reports\',[\s\S]*?interest:\s*\'Payment services\',[\s\S]*?iconSvg:\s*\$sce\.trustAsHtml\([^\)]+\)\s*\},?'

match_partner = re.search(pattern_partner, app_js)
match_analytics = re.search(pattern_analytics, app_js)

if match_partner and match_analytics:
    partner_block = match_partner.group(0).strip()
    if not partner_block.endswith(','):
        partner_block += ','
    analytics_block = match_analytics.group(0).strip()
    if not analytics_block.endswith(','):
        analytics_block += ','

    # Remove both from current positions
    app_js = app_js.replace(match_partner.group(0), '')
    app_js = app_js.replace(match_analytics.group(0), '')

    # Insert analytics-reports (2nd last) and partner-support (last) right before closing ]; of services
    # Find the gift-cards block
    gift_cards_end = re.search(r'\{\s*id:\s*\'gift-cards\',[\s\S]*?iconSvg:\s*\$sce\.trustAsHtml\([^\)]+\)\s*\}', app_js)
    if gift_cards_end:
        gc_block = gift_cards_end.group(0)
        # Ensure gc_block has a trailing comma
        new_end = gc_block + ',\n      ' + analytics_block + '\n      ' + partner_block.rstrip(',')
        app_js = app_js.replace(gc_block, new_end)
        print("Rearranged services array: 2nd last analytics-reports, last partner-support.")
    else:
        print("Warning: could not find gift-cards block!")
else:
    print("Warning: could not find partner or analytics block!")

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)
print("Updated js/app.js")

# 2. Update views/home.html: remove how-we-work and documents sections
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

# Remove section how-we-work
pattern_how = r'<!-- =+\s*9\.\s*HOW WE WORK[\s\S]*?<section id="how-we-work"[\s\S]*?</section>'
if re.search(pattern_how, home_html):
    home_html = re.sub(pattern_how, '', home_html)
    print("Removed how-we-work section from views/home.html")
else:
    # fallback
    s_idx = home_html.find('id="how-we-work"')
    if s_idx != -1:
        s_start = home_html.rfind('<section', 0, s_idx)
        s_end = home_html.find('</section>', s_idx) + len('</section>')
        home_html = home_html[:s_start] + home_html[s_end:]
        print("Fallback removed how-we-work from views/home.html")

# Remove section documents / onboarding
pattern_docs = r'<!-- =+\s*10\.\s*REQUIRED DOCUMENTS CHECKLIST[\s\S]*?<section id="documents"[\s\S]*?</section>'
if re.search(pattern_docs, home_html):
    home_html = re.sub(pattern_docs, '', home_html)
    print("Removed documents/onboarding section from views/home.html")
else:
    s_idx = home_html.find('id="documents"')
    if s_idx != -1:
        s_start = home_html.rfind('<section', 0, s_idx)
        s_end = home_html.find('</section>', s_idx) + len('</section>')
        home_html = home_html[:s_start] + home_html[s_end:]
        print("Fallback removed documents from views/home.html")

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_html)
print("Updated views/home.html")

# 3. Update index.html: remove navbar, mobile menu, and footer links
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Desktop navbar link
index_html = re.sub(r'<li>\s*<a ng-click="scrollToAnchor\(\'how-we-work\', \$event\)"[^>]*>How We Work</a>\s*</li>', '', index_html)

# Mobile menu link
index_html = re.sub(r'<li>\s*<a ng-click="scrollToAnchor\(\'how-we-work\', \$event\); closeMobileMenu\(\)"[^>]*>How We Work</a>\s*</li>', '', index_html)

# Footer link
index_html = re.sub(r'<li>\s*<a ng-click="scrollToAnchor\(\'how-we-work\', \$event\)"[^>]*>[^<]*How We Work</a>\s*</li>', '', index_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print("Updated index.html links")

