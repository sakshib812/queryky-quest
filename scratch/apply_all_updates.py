import re

# 1. Update views/home.html
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

# Add video to hero section
if '<video' not in home_html:
    hero_start = '<section id="hero" class="hero-section" aria-labelledby="hero-heading">\n'
    video_block = '''  <!-- Background Video Overlay -->
  <div class="hero-video-bg-wrap" aria-hidden="true">
    <video class="hero-bg-video" autoplay loop muted playsinline poster="">
      <source src="bg_video.mp4" type="video/mp4">
      <source src="public/bg_video.mp4" type="video/mp4">
    </video>
    <div class="hero-video-overlay"></div>
  </div>\n'''
    home_html = home_html.replace(hero_start, hero_start + video_block)

# In travel teaser: remove duration, set object-position top center, center header & button
home_html = re.sub(
    r'<span class="travel-card-duration">\{\{pkg\.duration\}\}</span>',
    '',
    home_html
)
home_html = re.sub(
    r'style="object-position:\s*\{\{pkg\.focalPoint[^}]*\}\};"',
    'style="object-position: top center !important;"',
    home_html
)

# Center travel teaser header and button
old_travel_header = '''    <div class="section-header" style="margin-bottom: 32px;">
      <span class="section-eyebrow">TRAVEL PACKAGES</span>
      <h2 class="section-title" style="margin-bottom: 6px;">Holiday packages for popular destinations</h2>
      <p class="section-subtitle">Curated itineraries with hotels, transfers and sightseeing.</p>
    </div>'''

new_travel_header = '''    <div class="section-header" style="text-align: center; max-width: 680px; margin: 0 auto 32px;">
      <div style="display: flex; justify-content: center;"><span class="section-eyebrow">TRAVEL PACKAGES</span></div>
      <h2 class="section-title" style="margin-bottom: 6px;">Holiday packages for popular destinations</h2>
      <p class="section-subtitle">Curated itineraries with hotels, transfers and sightseeing.</p>
    </div>'''

if old_travel_header in home_html:
    home_html = home_html.replace(old_travel_header, new_travel_header)

old_travel_btn = '''    <div style="margin-top: 28px;">
      <a href="#/travel" class="btn btn-primary">
        View all packages
      </a>
    </div>'''

new_travel_btn = '''    <div style="text-align: center; margin-top: 32px;">
      <a href="#/travel" class="btn btn-primary">
        View all packages
      </a>
    </div>'''

if old_travel_btn in home_html:
    home_html = home_html.replace(old_travel_btn, new_travel_btn)

# Center gift cards teaser header, cards grid, and button
old_gc_header = '''    <div class="section-header" style="margin-bottom: 32px;">
      <span class="section-eyebrow">GIFT CARDS</span>
      <h2 class="section-title" style="margin-bottom: 6px;">Popular brand gift cards</h2>
      <p class="section-subtitle">Choose from leading brands across shopping, dining and travel.</p>
    </div>'''

new_gc_header = '''    <div class="section-header" style="text-align: center; max-width: 680px; margin: 0 auto 32px;">
      <div style="display: flex; justify-content: center;"><span class="section-eyebrow">GIFT CARDS</span></div>
      <h2 class="section-title" style="margin-bottom: 6px;">Popular brand gift cards</h2>
      <p class="section-subtitle">Choose from leading brands across shopping, dining and travel.</p>
    </div>'''

if old_gc_header in home_html:
    home_html = home_html.replace(old_gc_header, new_gc_header)

home_html = home_html.replace(
    '<div class="giftcards-square-grid">',
    '<div class="giftcards-square-grid" style="justify-content: center; margin: 0 auto;">'
)

old_gc_btn = '''    <div style="margin-top: 28px;">
      <a href="#/gift-cards" class="btn btn-secondary">
        View all gift cards
      </a>
    </div>'''

new_gc_btn = '''    <div style="text-align: center; margin-top: 32px;">
      <a href="#/gift-cards" class="btn btn-secondary">
        View all gift cards
      </a>
    </div>'''

if old_gc_btn in home_html:
    home_html = home_html.replace(old_gc_btn, new_gc_btn)

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_html)
print('Updated views/home.html')

# 2. Update views/travel.html
with open('views/travel.html', 'r', encoding='utf-8') as f:
    travel_html = f.read()

travel_html = re.sub(
    r'<span class="travel-card-duration">\{\{pkg\.duration\}\}</span>',
    '',
    travel_html
)
travel_html = re.sub(
    r'style="object-position:\s*\{\{pkg\.focalPoint[^}]*\}\};"',
    'style="object-position: top center !important;"',
    travel_html
)

with open('views/travel.html', 'w', encoding='utf-8') as f:
    f.write(travel_html)
print('Updated views/travel.html')

# 3. Update views/gift-cards.html
with open('views/gift-cards.html', 'r', encoding='utf-8') as f:
    gc_html = f.read()

gc_html = gc_html.replace(
    '<div class="giftcards-square-grid">',
    '<div class="giftcards-square-grid" style="justify-content: center; margin: 0 auto;">'
)

with open('views/gift-cards.html', 'w', encoding='utf-8') as f:
    f.write(gc_html)
print('Updated views/gift-cards.html')

# 4. Update views/gift-card-detail.html
with open('views/gift-card-detail.html', 'r', encoding='utf-8') as f:
    detail_html = f.read()

old_img_col = '''      <!-- Left Column: Square Brand Image (max 420px, radius 18px, no background, no tilt) -->
      <div class="detail-image-column">
        <div class="detail-square-image-box" aria-label="{{giftCard.name}} gift card preview">
          <img
            ng-if="giftCard.image"
            ng-src="{{giftCard.image}}"
            class="detail-square-img"
            alt="{{giftCard.name}} gift card"
            loading="eager"
            decoding="async"
          />
          <!-- Fallback tile for Blinkit -->
          <div ng-if="!giftCard.image" class="giftcard-square-fallback detail-fallback-box">
            <span class="gc-fallback-name" style="font-size: 20px;">{{giftCard.name}}</span>
          </div>
        </div>
      </div>'''

new_img_col = '''      <!-- Left Column: Voucher Card Image (like image 3, ~16:10 / 1.71 ratio with rounded corners and no watermark) -->
      <div class="detail-image-column">
        <div class="detail-voucher-image-box" aria-label="{{giftCard.name}} gift card preview">
          <img
            ng-if="giftCard.voucherImage || giftCard.image"
            ng-src="{{giftCard.voucherImage || giftCard.image}}"
            class="detail-voucher-img"
            alt="{{giftCard.name}} gift card"
            loading="eager"
            decoding="async"
          />
          <div ng-if="!giftCard.voucherImage && !giftCard.image" class="giftcard-square-fallback detail-fallback-box">
            <span class="gc-fallback-name" style="font-size: 20px;">{{giftCard.name}}</span>
          </div>
        </div>
      </div>'''

if old_img_col in detail_html:
    detail_html = detail_html.replace(old_img_col, new_img_col)
else:
    # regex replace
    detail_html = re.sub(
        r'<div class="detail-image-column">[\s\S]*?</div>\s*</div>\s*</div>',
        new_img_col,
        detail_html,
        count=1
    )

with open('views/gift-card-detail.html', 'w', encoding='utf-8') as f:
    f.write(detail_html)
print('Updated views/gift-card-detail.html')

