import re

with open('views/home.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Find all section headers or h2 tags
sections = re.findall(r'<section\s+id="([^"]+)"[^>]*>', text)
print("Sections found:", sections)

for sec in sections:
    # find section content
    pattern = r'<section\s+id="' + sec + r'"[^>]*>(.*?)</section>'
    m = re.search(pattern, text, re.DOTALL)
    if m:
        sec_body = m.group(1)
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', sec_body, re.DOTALL)
        header_div = re.search(r'<div class="([^"]*section-header[^"]*)"', sec_body)
        print(f"\n--- Section #{sec} ---")
        if header_div:
            print("Header class:", header_div.group(1))
        if h2:
            print("H2:", re.sub(r'\s+', ' ', h2.group(0))[:120])

