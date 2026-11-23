import os
import re

print("Applying current user fixes...")

# ==============================================================================
# 1. FIX CSS IN css/style.css
# ==============================================================================
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# 1.1 Remove conflicting display: none !important on hero-bg-video around line 6404
conflict_display_none = '''.hero-bg-video,
.hero-section::before,
.hero-section::after {
  display: none !important;
}'''

fixed_display_none = '''.hero-section::before,
.hero-section::after {
  display: none !important;
}'''

if conflict_display_none in css:
    css = css.replace(conflict_display_none, fixed_display_none)
    print("Removed conflicting display:none from .hero-bg-video!")

# 1.2 Enforce video visibility, blur, and scale
video_rules = '''
/* Video Hero Fix: Make video fully visible, playing, and smoothly blurred */
.hero-video-bg-wrap {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  z-index: 0 !important;
  overflow: hidden !important;
  pointer-events: none !important;
  background: transparent !important;
}

.hero-bg-video {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  z-index: 0 !important;
  display: block !important;
  opacity: 0.90 !important;
  pointer-events: none !important;
  filter: blur(4px) !important;
  transform: scale(1.05) !important;
}

.hero-video-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: rgba(246, 244, 252, 0.40) !important;
  backdrop-filter: blur(2px) !important;
  z-index: 1 !important;
}

.hero-section .container.relative-z {
  position: relative !important;
  z-index: 2 !important;
}

/* 3. Gift Cards Section: Centered alignment for 4 cards */
.giftcards-square-grid {
  display: flex !important;
  flex-wrap: wrap !important;
  justify-content: center !important;
  align-items: center !important;
  gap: 24px !important;
  max-width: 960px !important;
  margin: 0 auto !important;
}

.giftcard-square-tile {
  width: 200px !important;
  flex: 0 0 200px !important;
  text-align: center !important;
}

/* 4. Compact Navbar Height */
.site-header {
  height: 48px !important;
  min-height: 48px !important;
  padding: 0 18px !important;
  top: 10px !important;
}

.site-header.scrolled {
  top: 6px !important;
  height: 44px !important;
  min-height: 44px !important;
}

.header-inner {
  height: 100% !important;
}

.nav-link,
.nav-dropdown-trigger {
  font-size: 13.5px !important;
  padding: 4px 10px !important;
}

.brand-logo-img {
  height: 28px !important;
  width: auto !important;
}

.site-header .btn {
  padding: 5px 16px !important;
  font-size: 0.82rem !important;
  height: 32px !important;
  line-height: 20px !important;
}
'''

css += video_rules

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated css/style.css successfully!")

# ==============================================================================
# 2. UPDATE views/home.html:
#    - Tagline in eyebrow: "B2B PAYMENTS · TRAVEL & GIFTING FOR PARTNERS"
# ==============================================================================
with open('views/home.html', 'r', encoding='utf-8') as f:
    home = f.read()

# Update eyebrow pill
home = home.replace(
    '<span>PAYMENTS &middot; TRAVEL &middot; GIFTING</span>',
    '<span>B2B PAYMENTS &middot; TRAVEL &middot; GIFTING FOR PARTNERS</span>'
)
home = home.replace(
    '<span>PAYMENTS · TRAVEL · GIFTING</span>',
    '<span>B2B PAYMENTS · TRAVEL · GIFTING FOR PARTNERS</span>'
)

# Ensure Gift cards grid has centered flex style inline as well
home = home.replace(
    '<div class="giftcards-square-grid" style="justify-content: center; margin: 0 auto;">',
    '<div class="giftcards-square-grid" style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 24px; max-width: 960px; margin: 0 auto;">'
)

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home)

print("Updated views/home.html!")

# ==============================================================================
# 3. UPDATE index.html:
#    - Use provided logo: images/quirky-quest-logo.png in header
#    - Use provided white logo: images/quirky-quest-logo-white.png in footer
#    - Title and meta with "B2B payments, travel & gifting for partners"
#    - Sync views/home.html
# ==============================================================================
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

# Update title
idx = re.sub(
    r'<title>.*?</title>',
    '<title>Quirky Quest | B2B Payments, Travel &amp; Gifting for Partners</title>',
    idx
)

# Update description
idx = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="Quirky Quest helps retailers, travel agents and partners offer B2B payments, travel packages and brand gift cards.">',
    idx
)

# Header logo
idx = re.sub(
    r'<img src="images/lavira-logo\.svg"[^>]*>',
    '<img src="images/quirky-quest-logo.png" alt="Quirky Quest Logo" class="brand-logo-img" style="border-radius: 0; box-shadow: none; width: auto; height: 28px;">',
    idx
)

# Mobile menu logo
idx = re.sub(
    r'<img src="images/lavira-logo\.svg" alt="[^"]*" height="34">',
    '<img src="images/quirky-quest-logo.png" alt="Quirky Quest" height="28" style="width: auto;">',
    idx
)

# Footer logo
idx = re.sub(
    r'<img src="images/lavira-logo-white\.svg"[^>]*>',
    '<img src="images/quirky-quest-logo-white.png" alt="Quirky Quest Logo" class="footer-brand-logo-img" style="border-radius: 0; box-shadow: none; width: auto; height: 32px;">',
    idx
)

# Footer blurb
idx = idx.replace(
    'B2B partner network for digital payments, utility bill collections, domestic and international holiday tour bookings, and instant brand gift vouchers.',
    'B2B payments, travel &amp; gifting for partners. Comprehensive platform for retailers, distributors and corporate networks.'
)

# Synchronize inline home.html template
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

print("Saved index.html successfully!")

