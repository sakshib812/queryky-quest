import re

with open('data/giftCards.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add voucherImage to each card in giftCards array
# If voucherImage is not present, add it right after image
def add_voucher(match):
    block = match.group(0)
    slug_match = re.search(r'slug:\s*"([^"]+)"', block)
    if slug_match:
        slug = slug_match.group(1)
        if 'voucherImage' not in block:
            voucher_line = f'voucherImage: "public/giftcards/vouchers/{slug}.webp",\n      '
            block = re.sub(r'(image:\s*[^,\n]+,\n\s*)', r'\1' + voucher_line, block)
    return block

updated_content = re.sub(r'\{\s*id:\s*"[^"]+",[\s\S]*?amounts:\s*\[[\d,\s]+\]\s*\}', add_voucher, content)

with open('data/giftCards.js', 'w', encoding='utf-8') as f:
    f.write(updated_content)

print('Updated data/giftCards.js with voucherImage properties.')

