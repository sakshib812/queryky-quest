import re

def update_app_js():
    with open('js/app.js', 'r', encoding='utf-8') as f:
        content = f.read()

    # Fix FaqController to use SITE_CONTENT
    content = content.replace(
        "var siteContent = $window.LaviraSiteContent || {};",
        "var siteContent = $window.SITE_CONTENT || $window.LaviraSiteContent || {};"
    )

    with open('js/app.js', 'w', encoding='utf-8') as f:
        f.write(content)
    print('js/app.js updated with SITE_CONTENT fallback!')

def update_style_css():
    with open('css/style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    adjustments = '''
/* ==========================================================================
   USER REVISION: Remove floating cards, center all section headings, fix mobile
   ========================================================================== */

/* 1. Remove floating mini-cards completely */
.hero-mini-card {
  display: none !important;
}

/* 2. Each section heading aligned centrally */
.section-header {
  text-align: center !important;
  margin-left: auto !important;
  margin-right: auto !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
}

.section-header .section-eyebrow,
.section-header .section-title,
.section-header .section-subtitle,
.section-eyebrow,
.section-title,
.section-subtitle {
  text-align: center !important;
  margin-left: auto !important;
  margin-right: auto !important;
}

/* 3. Page Banners Centered */
.page-banner {
  text-align: center !important;
}
.page-banner nav,
.page-banner h1,
.page-banner p {
  text-align: center !important;
  margin-left: auto !important;
  margin-right: auto !important;
}

/* 4. Mobile layout fixes for Roles & Contact */
@media (max-width: 900px) {
  .roles-tabbed-layout {
    grid-template-columns: 1fr !important;
    gap: 20px !important;
  }
  .contact-page-grid {
    grid-template-columns: 1fr !important;
    gap: 32px !important;
  }
}

.contact-page-grid {
  display: grid;
  grid-template-columns: 1fr 380px;
  gap: 48px;
  align-items: start;
}

.travel-filter-row-1 {
  display: flex !important;
  align-items: center !important;
  gap: 16px !important;
  flex-wrap: wrap !important;
  margin-bottom: 12px !important;
}
'''

    if 'USER REVISION: Remove floating cards' not in css:
        css += adjustments
        with open('css/style.css', 'w', encoding='utf-8') as f:
            f.write(css)
        print('css/style.css updated with centered headings & hidden mini-cards!')
    else:
        print('css/style.css already has revision css.')

def update_views_home():
    with open('views/home.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove any remaining hero-mini-card elements from home.html
    content = re.sub(r'<div class="hero-mini-card\b[^"]*"[^>]*>.*?</div>\s*', '', content, flags=re.DOTALL)

    # 2. Bill payments: center heading
    old_bill_head = '''    <div class="bill-grid-layout">
      <!-- Left Info Column -->
      <div class="bill-left-col">
        <span class="section-eyebrow">BILL PAYMENTS</span>
        <h2 id="bill-heading" class="section-title">Every everyday bill, one friendly counter</h2>
        <p class="section-subtitle">
          Help customers pay utilities, fees and subscriptions with instant confirmation and receipts.
        </p>'''

    # If bill-left-col had the heading, let's make a top centered section-header
    # Let's inspect bill section in views/home.html
    # Replace travel teaser header to be centrally aligned
    old_travel_teaser_hdr = '''    <div class="section-header" style="display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 20px; margin-bottom: 32px;">
      <div>
        <span class="section-eyebrow">TRAVEL</span>
        <h2 class="section-title" style="margin-bottom: 6px;">Holidays your customers will remember</h2>
        <p class="section-subtitle">Browse domestic and international packages and send an enquiry in seconds.</p>
      </div>
      <div>
        <div class="segmented-control" style="display: inline-flex; background: var(--white); border: 1px solid var(--border); border-radius: 999px; padding: 4px;">
          <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'all'}" ng-click="filterTeaserPackages('all')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'all' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">All</button>
          <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'domestic'}" ng-click="filterTeaserPackages('domestic')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'domestic' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">Domestic</button>
          <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'international'}" ng-click="filterTeaserPackages('international')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'international' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">International</button>
        </div>
      </div>
    </div>'''

    new_travel_teaser_hdr = '''    <div class="section-header text-center" style="margin-bottom: 36px;">
      <span class="section-eyebrow">TRAVEL</span>
      <h2 class="section-title" style="margin-bottom: 8px;">Holidays your customers will remember</h2>
      <p class="section-subtitle" style="margin-bottom: 20px;">Browse domestic and international packages and send an enquiry in seconds.</p>
      <div class="segmented-control" style="display: inline-flex; background: var(--white); border: 1px solid var(--border); border-radius: 999px; padding: 4px; margin: 0 auto;">
        <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'all'}" ng-click="filterTeaserPackages('all')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'all' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">All</button>
        <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'domestic'}" ng-click="filterTeaserPackages('domestic')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'domestic' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">Domestic</button>
        <button type="button" class="btn-pill-tab" ng-class="{'active': travelFilter === 'international'}" ng-click="filterTeaserPackages('international')" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;" ng-style="travelFilter === 'international' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}">International</button>
      </div>
    </div>'''
    content = content.replace(old_travel_teaser_hdr, new_travel_teaser_hdr)

    # Documents checklist: center heading
    old_docs_hdr = '''        <span class="section-eyebrow">ONBOARDING READY</span>
        <h2 id="docs-heading" class="section-title">Keep these handy</h2>
        <p class="section-subtitle" style="margin-bottom: 24px;">Standard verification records required for seamless account activation.</p>'''

    new_docs_hdr = '''        <div class="section-header text-center" style="margin-bottom: 28px;">
          <span class="section-eyebrow">ONBOARDING READY</span>
          <h2 id="docs-heading" class="section-title">Keep these handy</h2>
          <p class="section-subtitle">Standard verification records required for seamless account activation.</p>
        </div>'''
    content = content.replace(old_docs_hdr, new_docs_hdr)

    # FAQ section: Add centered section-header above 2 columns
    old_faq_block = '''<section id="faq" class="faq-section" aria-labelledby="faq-heading" ng-controller="FaqController">
  <div class="container">
    <div class="faq-two-col-layout">
      <!-- Left Sticky Column -->
      <div class="faq-sticky-col">
        <span class="section-eyebrow">GOT QUESTIONS?</span>
        <h2 id="faq-heading" class="section-title">Questions, answered</h2>
        <p class="section-subtitle" style="margin-bottom: 24px;">
          Find answers to common queries regarding partner onboarding, payment handling, holiday travel inquiries, and gift cards.
        </p>
        <div style="background: var(--surface); border: 1px solid var(--border); border-radius: 16px; padding: 20px;">
          <h4 style="font-size: 0.95rem; font-weight: 700; color: var(--brand-700); margin-bottom: 6px;">Still need clarity?</h4>
          <p style="font-size: 0.85rem; color: var(--text-body); margin-bottom: 14px;">Our partner support team is happy to guide you through any questions.</p>
          <a ng-click="scrollToAnchor('hero', $event)" href="#hero" class="btn btn-primary btn-sm">Talk to our team &rarr;</a>
        </div>
      </div>'''

    new_faq_block = '''<section id="faq" class="faq-section" aria-labelledby="faq-heading" ng-controller="FaqController">
  <div class="container">
    <div class="section-header text-center" style="margin-bottom: 48px;">
      <span class="section-eyebrow">GOT QUESTIONS?</span>
      <h2 id="faq-heading" class="section-title">Questions, answered</h2>
      <p class="section-subtitle">Find answers to common queries regarding partner onboarding, payment handling, holiday travel inquiries, and gift cards.</p>
    </div>
    <div class="faq-two-col-layout">
      <!-- Left Sticky Column -->
      <div class="faq-sticky-col">
        <div style="background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 28px; text-align: center;">
          <h4 style="font-size: 1.05rem; font-weight: 700; color: var(--brand-700); margin-bottom: 8px;">Still need clarity?</h4>
          <p style="font-size: 0.88rem; color: var(--text-body); margin-bottom: 16px;">Our partner support team is happy to guide you through any questions.</p>
          <a ng-click="scrollToAnchor('hero', $event)" href="#hero" class="btn btn-primary btn-block">Talk to our team &rarr;</a>
        </div>
      </div>'''
    content = content.replace(old_faq_block, new_faq_block)

    with open('views/home.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/home.html updated with centered headings & mini-cards removed!')

def update_views_contact():
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Ensure contact grid uses responsive class
    content = re.sub(
        r'<div style="display: grid; grid-template-columns: 1fr 400px; gap: 48px; align-items: start;">',
        r'<div class="contact-page-grid">',
        content
    )
    # Remove any mini-card
    content = re.sub(r'<div class="hero-mini-card\b[^"]*"[^>]*>.*?</div>\s*', '', content, flags=re.DOTALL)

    with open('views/contact.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/contact.html updated!')

def sync_index_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove any mini-card from index.html
    content = re.sub(r'<div class="hero-mini-card\b[^"]*"[^>]*>.*?</div>\s*', '', content, flags=re.DOTALL)

    # Sync views/home.html into index.html
    with open('views/home.html', 'r', encoding='utf-8') as f:
        home_html = f.read()
    with open('views/travel.html', 'r', encoding='utf-8') as f:
        travel_html = f.read()
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        contact_html = f.read()

    content = re.sub(
        r'<script type="text/ng-template" id="views/home\.html">.*?</script>',
        '<script type="text/ng-template" id="views/home.html">\n' + home_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )
    content = re.sub(
        r'<script type="text/ng-template" id="views/travel\.html">.*?</script>',
        '<script type="text/ng-template" id="views/travel.html">\n' + travel_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )
    content = re.sub(
        r'<script type="text/ng-template" id="views/contact\.html">.*?</script>',
        '<script type="text/ng-template" id="views/contact.html">\n' + contact_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('index.html synchronized successfully!')

if __name__ == '__main__':
    update_app_js()
    update_style_css()
    update_views_home()
    update_views_contact()
    sync_index_html()

