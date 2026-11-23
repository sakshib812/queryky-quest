import re

with open('views/home.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove hero blobs
content = re.sub(r'\s*<!-- Soft Blurred Background Blobs -->\s*<div class="hero-blob hero-blob-1" aria-hidden="true"></div>\s*<div class="hero-blob hero-blob-2" aria-hidden="true"></div>', '', content)

# 2. Hero pill sparkle removal
content = re.sub(r'<span class="hero-pill-sparkle" aria-hidden="true">&#10022;</span>\s*', '', content)

# 3. Remove btn-arrow-icon inside hero buttons
content = content.replace('<span class="btn-arrow-icon" aria-hidden="true">&rarr;</span>', '')

# 4. Remove text-center from section-header across home.html
content = content.replace('section-header text-center', 'section-header')

# 5. Replace travel teaser grid with image-led grid
old_travel_teaser_pattern = r'<div class="travel-packages-grid">[\s\S]*?</div>\s*<div style="text-align: center; margin-top: 32px;">\s*<a href="#/travel" class="btn btn-primary" style="height: 40px; padding: 0 22px;">\s*View all packages &rarr;\s*</a>\s*</div>'

new_travel_teaser = '''<div class="travel-image-grid">
      <button
        type="button"
        ng-repeat="pkg in teaserPackages"
        class="travel-card-image-led"
        aria-haspopup="dialog"
        aria-label="Enquire about {{pkg.title}}"
        ng-click="openEnquiryModal(pkg, $event)"
      >
        <img
          ng-if="pkg.image"
          ng-src="{{pkg.image}}"
          class="travel-card-img"
          alt="{{pkg.alt || pkg.title}}"
          loading="lazy"
          decoding="async"
          style="object-position: {{pkg.focalPoint || '50% 35%'}};"
        />
        <div ng-if="!pkg.image" class="travel-card-placeholder">
          <svg class="travel-card-ph-icon" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
            <rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>
            <circle cx="9" cy="9" r="2"/>
            <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>
          </svg>
          <span class="travel-card-ph-title">{{pkg.title}}</span>
        </div>

        <div class="travel-card-scrim">
          <span class="travel-card-eyebrow">{{pkg.destination}}</span>
          <h3 class="travel-card-title">{{pkg.title}}</h3>
          <span class="travel-card-duration">{{pkg.duration}}</span>
          <p class="travel-card-desc" ng-if="pkg.description">{{pkg.description}}</p>
        </div>

        <div class="travel-card-affordance" aria-hidden="true">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="7" y1="17" x2="17" y2="7"></line>
            <polyline points="7 7 17 7 17 17"></polyline>
          </svg>
        </div>
      </button>
    </div>

    <div style="margin-top: 28px;">
      <a href="#/travel" class="btn btn-primary">
        View all packages
      </a>
    </div>'''

content = re.sub(old_travel_teaser_pattern, new_travel_teaser, content)

# 6. Replace gift cards teaser grid with square grid
old_gc_teaser_pattern = r'<div class="giftcards-responsive-grid">[\s\S]*?</div>\s*<div style="text-align: center; margin-top: 32px;">\s*<a href="#/gift-cards" class="btn btn-secondary" style="height: 40px; padding: 0 22px;">\s*View all gift cards &rarr;\s*</a>\s*</div>'

new_gc_teaser = '''<div class="giftcards-square-grid">
      <a
        ng-repeat="card in teaserGiftCards"
        ng-href="#/gift-cards/{{card.slug}}"
        class="giftcard-square-tile"
        aria-label="{{card.name}} gift card"
      >
        <div class="giftcard-square-frame">
          <img
            ng-if="card.image"
            ng-src="{{card.image}}"
            class="giftcard-square-img"
            alt="{{card.name}} gift card"
            loading="lazy"
            decoding="async"
          />
          <div ng-if="!card.image" class="giftcard-square-fallback">
            <span class="gc-fallback-name">{{card.name}}</span>
          </div>
        </div>
        <span class="giftcard-brand-name">{{card.name}}</span>
      </a>
    </div>

    <div style="margin-top: 28px;">
      <a href="#/gift-cards" class="btn btn-secondary">
        View all gift cards
      </a>
    </div>'''

content = re.sub(old_gc_teaser_pattern, new_gc_teaser, content)

# 7. Final CTA band gradient replaced with flat solid --brand-900
content = re.sub(
    r'<section class="final-cta-band" aria-labelledby="final-cta-heading" style="[^"]*"',
    '<section class="final-cta-band" aria-labelledby="final-cta-heading" style="padding: 64px 0; background: var(--brand-900); color: var(--white); text-align: center;"',
    content
)

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated views/home.html successfully.")

