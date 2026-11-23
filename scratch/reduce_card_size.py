import re

def update_css():
    with open('css/style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    # Replace .hero-contact-card dimensions
    old_card_block = '''.hero-contact-card {
  width: 100% !important;
  max-width: 520px !important;
  background: var(--white) !important;
  border: 1px solid var(--border) !important;
  border-radius: 24px !important;
  box-shadow: var(--shadow-lift) !important;
  padding: 32px !important;
  box-sizing: border-box !important;
  position: relative !important;
}

.hero-card-header {
  margin-bottom: 20px !important;
}

.hero-card-badge {
  display: inline-block !important;
  font-size: 0.72rem !important;
  font-weight: 800 !important;
  letter-spacing: 0.08em !important;
  color: var(--brand-600) !important;
  background: var(--brand-50) !important;
  border: 1px solid var(--brand-100) !important;
  padding: 3px 10px !important;
  border-radius: 999px !important;
  margin-bottom: 8px !important;
}

.hero-card-title {
  font-family: var(--font-heading) !important;
  font-size: 1.55rem !important;
  font-weight: 800 !important;
  color: var(--text-strong) !important;
  margin: 0 0 4px 0 !important;
  line-height: 1.2 !important;
}

.hero-card-subtitle {
  font-size: 0.88rem !important;
  color: var(--text-body) !important;
  margin: 0 !important;
}

.hero-form-body {
  display: flex !important;
  flex-direction: column !important;
  gap: 16px !important;
}

.form-row-2 {
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  gap: 14px !important;
  width: 100% !important;
}'''

    new_card_block = '''.hero-contact-card {
  width: 100% !important;
  max-width: 440px !important;
  background: var(--white) !important;
  border: 1px solid var(--border) !important;
  border-radius: 20px !important;
  box-shadow: var(--shadow-lift) !important;
  padding: 22px 24px !important;
  box-sizing: border-box !important;
  position: relative !important;
}

.hero-card-header {
  margin-bottom: 12px !important;
}

.hero-card-badge {
  display: inline-block !important;
  font-size: 0.7rem !important;
  font-weight: 800 !important;
  letter-spacing: 0.08em !important;
  color: var(--brand-600) !important;
  background: var(--brand-50) !important;
  border: 1px solid var(--brand-100) !important;
  padding: 2px 8px !important;
  border-radius: 999px !important;
  margin-bottom: 6px !important;
}

.hero-card-title {
  font-family: var(--font-heading) !important;
  font-size: 1.28rem !important;
  font-weight: 800 !important;
  color: var(--text-strong) !important;
  margin: 0 0 2px 0 !important;
  line-height: 1.2 !important;
}

.hero-card-subtitle {
  font-size: 0.82rem !important;
  color: var(--text-body) !important;
  margin: 0 !important;
}

.hero-form-body {
  display: flex !important;
  flex-direction: column !important;
  gap: 11px !important;
}

.form-row-2 {
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  gap: 10px !important;
  width: 100% !important;
}'''

    if old_card_block in css:
        css = css.replace(old_card_block, new_card_block)
        print('Replaced hero-contact-card block!')
    else:
        print('Warning: old_card_block not found exactly, appending overrides')

    # Update input heights and padding
    old_inputs = '''.form-input, .form-select {
  width: 100% !important;
  height: 48px !important;
  box-sizing: border-box !important;
  border-radius: 14px !important;
  border: 1px solid var(--border) !important;
  background: var(--white) !important;
  color: var(--text-strong) !important;
  font-family: var(--font-body) !important;
  font-size: 0.92rem !important;
  padding: 0 14px !important;
  outline: none !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}'''

    new_inputs = '''.form-input, .form-select {
  width: 100% !important;
  height: 42px !important;
  box-sizing: border-box !important;
  border-radius: 12px !important;
  border: 1px solid var(--border) !important;
  background: var(--white) !important;
  color: var(--text-strong) !important;
  font-family: var(--font-body) !important;
  font-size: 0.88rem !important;
  padding: 0 12px !important;
  outline: none !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}'''
    css = css.replace(old_inputs, new_inputs)

    # Mobile input wrapper
    old_mobile_wrap = '''.mobile-input-wrapper {
  display: flex !important;
  align-items: stretch !important;
  border: 1px solid var(--border) !important;
  border-radius: 14px !important;
  background: var(--white) !important;
  overflow: hidden !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
  height: 48px !important;
  box-sizing: border-box !important;
}'''

    new_mobile_wrap = '''.mobile-input-wrapper {
  display: flex !important;
  align-items: stretch !important;
  border: 1px solid var(--border) !important;
  border-radius: 12px !important;
  background: var(--white) !important;
  overflow: hidden !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
  height: 42px !important;
  box-sizing: border-box !important;
}'''
    css = css.replace(old_mobile_wrap, new_mobile_wrap)

    css = css.replace('height: 46px !important;\n  border-radius: 0 14px 14px 0 !important;', 'height: 40px !important;\n  border-radius: 0 12px 12px 0 !important;')
    css = css.replace('min-height: 88px !important;\n  padding: 14px !important;', 'min-height: 60px !important;\n  padding: 10px 12px !important;')

    # Label top position
    css = css.replace('top: 14px !important;', 'top: 11px !important;')

    # Override for contact page grid
    css = css.replace('grid-template-columns: 1fr 380px;', 'grid-template-columns: 1fr 320px;')

    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print('style.css updated with reduced card sizes!')

def update_contact_html():
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Reduce padding of contact-info card
    content = content.replace('padding: 36px;', 'padding: 24px;')
    content = content.replace('margin-bottom: 24px;', 'margin-bottom: 16px;')
    content = content.replace('font-size: 1.35rem;', 'font-size: 1.15rem;')

    with open('views/contact.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/contact.html updated!')

def sync_index():
    with open('views/home.html', 'r', encoding='utf-8') as f:
        home_html = f.read()
    with open('views/travel.html', 'r', encoding='utf-8') as f:
        travel_html = f.read()
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        contact_html = f.read()

    with open('index.html', 'r', encoding='utf-8') as f:
        idx = f.read()

    idx = re.sub(
        r'<script type="text/ng-template" id="views/home\.html">.*?</script>',
        '<script type="text/ng-template" id="views/home.html">\n' + home_html + '\n  </script>',
        idx,
        flags=re.DOTALL
    )
    idx = re.sub(
        r'<script type="text/ng-template" id="views/travel\.html">.*?</script>',
        '<script type="text/ng-template" id="views/travel.html">\n' + travel_html + '\n  </script>',
        idx,
        flags=re.DOTALL
    )
    idx = re.sub(
        r'<script type="text/ng-template" id="views/contact\.html">.*?</script>',
        '<script type="text/ng-template" id="views/contact.html">\n' + contact_html + '\n  </script>',
        idx,
        flags=re.DOTALL
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(idx)
    print('index.html re-synced!')

if __name__ == '__main__':
    update_css()
    update_contact_html()
    sync_index()

