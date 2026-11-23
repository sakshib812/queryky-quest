import os
import re

print("Starting all user updates...")

# ==============================================================================
# 1. UPDATE css/style.css:
#    - Slightly blur out bg video
#    - Neutral light theme for ticker chips & centered labels
#    - Center FAQ accordion column
# ==============================================================================
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Blur video
css = re.sub(
    r'\.hero-bg-video\s*\{([^}]+)\}',
    r'''.hero-bg-video {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  z-index: -2;
  opacity: 0.92;
  pointer-events: none;
  filter: blur(5px);
  transform: scale(1.04);
}''',
    css
)

# Neutral light theme for both marquee rows
css = re.sub(
    r'\.chip-theme-lavender\s*\{[^}]+\}',
    r'''.chip-theme-lavender,
.chip-theme-violet,
.chip-theme-neutral {
  background: #FFFFFF !important;
  border: 1px solid #E2DDF4 !important;
  color: #2D234A !important;
  box-shadow: 0 2px 6px rgba(43, 27, 84, 0.05) !important;
}''',
    css
)

css = re.sub(
    r'\.chip-theme-violet\s*\{[^}]+\}',
    r'''.chip-theme-violet:hover,
.chip-theme-lavender:hover,
.chip-theme-neutral:hover {
  background: #F9F7FD !important;
  border-color: #C5B8EC !important;
  box-shadow: 0 4px 10px rgba(43, 27, 84, 0.10) !important;
}''',
    css
)

# Centered FAQ styles
faq_centered_css = '''
/* Centered FAQ Layout */
.faq-centered-col {
  max-width: 820px;
  margin: 0 auto;
  width: 100%;
}
'''
if '.faq-centered-col' not in css:
    css += faq_centered_css

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated css/style.css!")

# ==============================================================================
# 2. UPDATE images/lavira-logo.svg & images/lavira-logo-white.svg:
#    - Replace Monogram "L" with "Q"
#    - Replace "Lavira" with "Quirky Quest"
# ==============================================================================
logo_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 60" fill="none" width="260" height="60">
  <defs>
    <linearGradient id="quirkyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5336A8" />
      <stop offset="50%" stop-color="#6D4FC9" />
      <stop offset="100%" stop-color="#9C82EA" />
    </linearGradient>
    <linearGradient id="sparkleGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#DDD3FA" />
    </linearGradient>
  </defs>
  <!-- Rounded Lavender Gradient Badge -->
  <rect x="4" y="6" width="48" height="48" rx="14" fill="url(#quirkyGrad)" />
  <!-- Stylized Q Monogram -->
  <circle cx="28" cy="28" r="10.5" stroke="#FFFFFF" stroke-width="3" fill="none" />
  <path d="M35 35 L41 41" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" />
  <!-- Sparkle Accent -->
  <path d="M40 16 C40 18.5 42 18.5 42 18.5 C42 18.5 40 18.5 40 21 C40 18.5 38 18.5 38 18.5 C38 18.5 40 18.5 40 16 Z" fill="url(#sparkleGrad)" />
  <!-- Wordmark "Quirky Quest" -->
  <text x="62" y="38" font-family="'Plus Jakarta Sans', 'Outfit', 'Segoe UI', sans-serif" font-size="22" font-weight="800" fill="#1D1533" letter-spacing="-0.3">Quirky Quest</text>
</svg>'''

logo_white_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 60" fill="none" width="260" height="60">
  <defs>
    <linearGradient id="quirkyWhiteGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6D4FC9" />
      <stop offset="100%" stop-color="#8A6FE0" />
    </linearGradient>
  </defs>
  <!-- Rounded Lavender Badge -->
  <rect x="4" y="6" width="48" height="48" rx="14" fill="url(#quirkyWhiteGrad)" />
  <!-- Stylized Q Monogram -->
  <circle cx="28" cy="28" r="10.5" stroke="#FFFFFF" stroke-width="3" fill="none" />
  <path d="M35 35 L41 41" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" />
  <!-- Sparkle Accent -->
  <path d="M40 16 C40 18.5 42 18.5 42 18.5 C42 18.5 40 18.5 40 21 C40 18.5 38 18.5 38 18.5 C38 18.5 40 18.5 40 16 Z" fill="#DDD3FA" />
  <!-- Wordmark "Quirky Quest" in White -->
  <text x="62" y="38" font-family="'Plus Jakarta Sans', 'Outfit', 'Segoe UI', sans-serif" font-size="22" font-weight="800" fill="#FFFFFF" letter-spacing="-0.3">Quirky Quest</text>
</svg>'''

with open('images/lavira-logo.svg', 'w', encoding='utf-8') as f:
    f.write(logo_svg)

with open('images/lavira-logo-white.svg', 'w', encoding='utf-8') as f:
    f.write(logo_white_svg)

print("Updated logo SVGs with Quirky Quest branding!")

# ==============================================================================
# 3. UPDATE js/app.js:
#    - In FaqController, set openIndex = -1 so no question is open by default
#    - Replace Lavira references with Quirky Quest
# ==============================================================================
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

app_js = app_js.replace('$scope.openIndex = 0;', '$scope.openIndex = -1;')
app_js = app_js.replace("Lavira helps retailers", "Quirky Quest helps retailers")
app_js = app_js.replace("partner with Lavira", "partner with Quirky Quest")
app_js = app_js.replace("contacted by Lavira", "contacted by Quirky Quest")

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Updated js/app.js (FAQ default closed & brand names)!")

# ==============================================================================
# 4. UPDATE views/home.html:
#    - Center marquee headings, neutral styling for row 2
#    - Remove role-hierarchy-diagram from partner cards
#    - Remove FAQ left card, center FAQ questions
#    - Update address, phone, GSTIN, directors & Quirky Quest brand details
# ==============================================================================
with open('views/home.html', 'r', encoding='utf-8') as f:
    home = f.read()

# 4.1 Marquee Section: Center headings, neutral light chips for row 2
home = home.replace(
    '<span class="ticker-label" style="display: block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); margin-bottom: 14px; text-transform: uppercase;">\n        WHO CAN PARTNER WITH US\n      </span>',
    '<div style="text-align: center; margin-bottom: 14px;"><span class="ticker-label" style="display: inline-block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); text-transform: uppercase; text-align: center;">WHO CAN PARTNER WITH US</span></div>'
)

home = home.replace(
    '<span class="ticker-label" style="display: block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); margin-bottom: 14px; text-transform: uppercase;">\n        Services we offer\n      </span>',
    '<div style="text-align: center; margin-bottom: 14px;"><span class="ticker-label" style="display: inline-block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); text-transform: uppercase; text-align: center;">SERVICES WE OFFER</span></div>'
)

# Row 2 chips: remove chip-theme-violet, use neutral light chip class
home = home.replace('ticker-chip-themed chip-theme-violet', 'ticker-chip-themed chip-theme-neutral')
home = home.replace('ticker-chip-themed chip-theme-lavender', 'ticker-chip-themed chip-theme-neutral')

# 4.2 Partner Network: Remove hierarchy diagram
hierarchy_marker = '<!-- Hierarchy Visual Indicator -->'
if hierarchy_marker in home:
    start_diag = home.find(hierarchy_marker)
    end_diag = home.find('</div>', home.find('<div class="role-hierarchy-diagram"', start_diag)) + 6
    home = home[:start_diag] + home[end_diag:]
    print("Removed role-hierarchy-diagram from partner cards!")

# 4.3 FAQ Section: Remove left card and center accordion list
old_faq_block = '''    <div class="faq-two-col-layout">
      <!-- Left Sticky Column -->
      <div class="faq-sticky-col">
        <div style="background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 28px; text-align: center;">
          <h4 style="font-size: 1.05rem; font-weight: 700; color: var(--brand-700); margin-bottom: 8px;">Still need clarity?</h4>
          <p style="font-size: 0.88rem; color: var(--text-body); margin-bottom: 16px;">Our partner support team is happy to guide you through any questions.</p>
          <a ng-click="scrollToAnchor('contact', $event)" href="#contact" class="btn btn-primary btn-block">Talk to our team &rarr;</a>
        </div>
      </div>

      <!-- Right Accordion Column -->
      <div class="faq-accordion-col">'''

new_faq_block = '''    <div class="faq-centered-col">
      <div class="faq-accordion-col">'''

if old_faq_block in home:
    home = home.replace(old_faq_block, new_faq_block)
    # Also remove extra closing div for faq-two-col-layout if needed
    print("Centered FAQ and removed left sticky card!")
else:
    # Alternative match
    start_two_col = home.find('<div class="faq-two-col-layout">')
    if start_two_col != -1:
        start_right_col = home.find('<div class="faq-accordion-col">', start_two_col)
        home = home[:start_two_col] + '<div class="faq-centered-col">\n      <div class="faq-accordion-col">' + home[start_right_col + len('<div class="faq-accordion-col">'):]
        print("Alternative replaced FAQ layout!")

# 4.4 Update Brand Name and Company Details in views/home.html
home = home.replace("Lavira helps retailers", "Quirky Quest helps retailers")
home = home.replace("partner with Lavira", "partner with Quirky Quest")
home = home.replace("contacted by Lavira", "contacted by Quirky Quest")
home = home.replace("Ready to grow with Lavira?", "Ready to grow with Quirky Quest?")

# Update Contact section left details
old_contact_details = '''        <div class="contact-details-list">
          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">PHONE</span>
              <a href="tel:[PHONE]" class="contact-detail-link">[PHONE]</a>
            </div>
          </div>

          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="4" width="20" height="16" rx="2" />
                <path d="M22 6l-10 7L2 6" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">EMAIL</span>
              <a href="mailto:[PUBLIC_EMAIL]" class="contact-detail-link">[PUBLIC_EMAIL]</a>
            </div>
          </div>

          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" />
                <circle cx="12" cy="10" r="3" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">ADDRESS</span>
              <address class="contact-detail-val">[ADDRESS]</address>
            </div>
          </div>
        </div>'''

new_contact_details = '''        <div class="contact-details-list">
          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z" />
                <circle cx="12" cy="10" r="3" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">SHOP ADDRESS</span>
              <address class="contact-detail-val">
                <strong>Near Darshan Dairy, Bus Stand Road</strong><br>
                Maur Mandi, Bathinda, Punjab 151509
              </address>
            </div>
          </div>

          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">PHONE</span>
              <a href="tel:+910000000000" class="contact-detail-link">+91 00000 00000</a>
              <span style="font-size: 0.78rem; color: var(--text-muted); margin-top: 2px;">Mon–Sat &middot; 10 AM – 9 PM</span>
            </div>
          </div>

          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="7" width="20" height="14" rx="2" />
                <path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">BUSINESS</span>
              <span class="contact-detail-val" style="font-weight: 700;">Quirky Quest E Commerce and Travel Solutions Pvt Ltd</span>
              <span style="font-size: 0.8rem; color: var(--text-muted); margin-top: 2px;">Directors: Sapna Rani, Yash Kumar</span>
            </div>
          </div>

          <div class="contact-detail-item">
            <span class="contact-detail-icon" aria-hidden="true">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="4" width="20" height="16" rx="2" />
                <path d="M7 15h0.01M17 15h0.01M7 9h10" />
              </svg>
            </span>
            <div class="contact-detail-text">
              <span class="contact-detail-label">GSTIN</span>
              <span class="contact-detail-val" style="font-weight: 700; letter-spacing: 0.5px;">03AABCQ0036E1Z7</span>
              <span style="font-size: 0.78rem; color: var(--text-muted); margin-top: 2px;">Registered Private Limited Company</span>
            </div>
          </div>
        </div>'''

if old_contact_details in home:
    home = home.replace(old_contact_details, new_contact_details)
    print("Updated contact details in views/home.html!")
else:
    # If already partially changed, replace the contact-details-list block
    list_start = home.find('<div class="contact-details-list">')
    list_end = home.find('</div>\n      </div>\n\n      <!-- Right Column: Enquiry Form Card -->', list_start)
    if list_start != -1 and list_end != -1:
        home = home[:list_start] + new_contact_details + home[list_end + 6:]
        print("Replaced contact details via slice in views/home.html!")

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home)

print("Saved views/home.html!")

# ==============================================================================
# 5. UPDATE index.html:
#    - Title, meta tags, schema with Quirky Quest
#    - Footer Registered Office & Contacts with Image 5 details
#    - Brand logo alt tags
# ==============================================================================
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Update title & meta
idx = idx.replace('<title>Lavira | Payments, Travel &amp; Gifting for Retailers &amp; Partners</title>',
                  '<title>Quirky Quest | Payments, Travel &amp; Gifting for Retailers &amp; Partners</title>')
idx = idx.replace('Lavira helps retailers', 'Quirky Quest helps retailers')
idx = idx.replace('partner with Lavira', 'partner with Quirky Quest')
idx = idx.replace('contacted by Lavira', 'contacted by Quirky Quest')
idx = idx.replace('Lavira Logo', 'Quirky Quest Logo')
idx = idx.replace('aria-label="Lavira Home"', 'aria-label="Quirky Quest Home"')
idx = idx.replace('Quirky Quest | Payments, Travel &amp; Gifting Platform', 'Quirky Quest | Payments, Travel &amp; Gifting Platform')

# Update Footer registered office and contacts
old_footer_office = '''        <div class="footer-col">
          <h3 class="footer-col-title">Registered Office</h3>
          <div class="footer-office-cards">
            <div class="footer-office-card" style="background: rgba(255, 255, 255, 0.05); border-color: rgba(255, 255, 255, 0.1);">
              <span class="office-card-label" style="color: var(--brand-300);">CORPORATE HEADQUARTERS</span>
              <address class="office-card-address" style="font-style: normal; margin: 4px 0 0; color: var(--brand-100);">
                <strong>Lavira</strong><br>
                [ADDRESS]
              </address>
            </div>
          </div>

          <h3 class="footer-col-title" style="margin-top: 18px;">Legal</h3>
          <ul class="footer-links-list" style="margin-bottom: 16px;">
            <li><a href="#/privacy-policy" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Privacy Policy</a></li>
            <li><a href="#/terms-and-conditions" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Terms &amp; Conditions</a></li>
            <li><a href="#/refund-policy" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Refund Policy</a></li>
          </ul>

          <div class="footer-direct-contacts">
            <a href="mailto:[PUBLIC_EMAIL]" class="footer-contact-line">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <rect x="2" y="4" width="20" height="16" rx="2" />
                <path d="M22 6l-10 7L2 6" />
              </svg>
              <span>[PUBLIC_EMAIL]</span>
            </a>
            <a href="tel:[PHONE]" class="footer-contact-line">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
              </svg>
              <span>[PHONE]</span>
            </a>
          </div>
        </div>'''

new_footer_office = '''        <div class="footer-col">
          <h3 class="footer-col-title">Shop &amp; Corporate Office</h3>
          <div class="footer-office-cards">
            <div class="footer-office-card" style="background: rgba(255, 255, 255, 0.05); border-color: rgba(255, 255, 255, 0.1);">
              <span class="office-card-label" style="color: var(--brand-300);">QUIRKY QUEST E COMMERCE AND TRAVEL SOLUTIONS PVT LTD</span>
              <address class="office-card-address" style="font-style: normal; margin: 6px 0 0; color: var(--brand-100); font-size: 0.88rem; line-height: 1.5;">
                Near Darshan Dairy, Bus Stand Road<br>
                Maur Mandi, Bathinda, Punjab 151509<br>
                <span style="display:block; margin-top:4px; font-size: 0.8rem; color: #D1C4E9;">GSTIN: 03AABCQ0036E1Z7</span>
                <span style="display:block; font-size: 0.8rem; color: #D1C4E9;">Directors: Sapna Rani, Yash Kumar</span>
              </address>
            </div>
          </div>

          <h3 class="footer-col-title" style="margin-top: 18px;">Legal</h3>
          <ul class="footer-links-list" style="margin-bottom: 16px;">
            <li><a href="#/privacy-policy" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Privacy Policy</a></li>
            <li><a href="#/terms-and-conditions" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Terms &amp; Conditions</a></li>
            <li><a href="#/refund-policy" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Refund Policy</a></li>
          </ul>

          <div class="footer-direct-contacts">
            <a href="tel:+910000000000" class="footer-contact-line">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z" />
              </svg>
              <span>+91 00000 00000 (Mon–Sat &middot; 10 AM – 9 PM)</span>
            </a>
            <a href="mailto:support@quirkyquest.in" class="footer-contact-line">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <rect x="2" y="4" width="20" height="16" rx="2" />
                <path d="M22 6l-10 7L2 6" />
              </svg>
              <span>support@quirkyquest.in</span>
            </a>
          </div>
        </div>'''

if old_footer_office in idx:
    idx = idx.replace(old_footer_office, new_footer_office)
    print("Updated footer registered office in index.html!")
else:
    # Alternative replace
    idx = idx.replace('[ADDRESS]', 'Near Darshan Dairy, Bus Stand Road, Maur Mandi, Bathinda, Punjab 151509')
    idx = idx.replace('[PHONE]', '+91 00000 00000')
    idx = idx.replace('[PUBLIC_EMAIL]', 'support@quirkyquest.in')

# Update copyright
idx = re.sub(
    r'&copy;\s*\d{4}\s*Lavira.*?reserved\.',
    '&copy; 2026 Quirky Quest E Commerce and Travel Solutions Pvt Ltd. All rights reserved.',
    idx
)

# Synchronize views/home.html into inline template in index.html
tpl_start_marker = '<script type="text/ng-template" id="views/home.html">'
tpl_end_marker = '</script>'

tpl_start = idx.find(tpl_start_marker)
if tpl_start != -1:
    content_after_start = idx[tpl_start + len(tpl_start_marker):]
    tpl_end = content_after_start.find(tpl_end_marker)
    if tpl_end != -1:
        idx = (
            idx[:tpl_start + len(tpl_start_marker)]
            + '\n'
            + home
            + '\n  '
            + content_after_start[tpl_end:]
        )
        print("Synchronized inline home.html template in index.html!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx)

print("Saved index.html!")

# ==============================================================================
# 6. UPDATE views/contact.html:
# ==============================================================================
if os.path.exists('views/contact.html'):
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        contact_page = f.read()

    contact_page = contact_page.replace('[ADDRESS]', 'Near Darshan Dairy, Bus Stand Road, Maur Mandi, Bathinda, Punjab 151509')
    contact_page = contact_page.replace('[PHONE]', '+91 00000 00000')
    contact_page = contact_page.replace('[PUBLIC_EMAIL]', 'support@quirkyquest.in')
    contact_page = contact_page.replace('Lavira', 'Quirky Quest')

    with open('views/contact.html', 'w', encoding='utf-8') as f:
        f.write(contact_page)
    print("Updated views/contact.html!")

print("All updates applied successfully!")

