import re
import os

print("Applying Mobile Brands feature...")

# ==============================================================================
# 1. UPDATE css/style.css
# ==============================================================================
with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

brands_css = '''
/* ==========================================================================
   MOBILE BRANDS HORIZONTAL SCROLL SECTION
   ========================================================================== */
.brands-section {
  padding: 60px 0 68px;
  background: var(--surface);
  position: relative;
  overflow: hidden;
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
}

.brands-header-row {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 24px;
  margin-bottom: 28px;
  flex-wrap: wrap;
}

.brands-header-text {
  max-width: 680px;
}

.brands-scroll-controls {
  display: flex;
  gap: 10px;
  align-items: center;
}

.brands-scroll-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: var(--white);
  border: 1.5px solid var(--border);
  color: var(--brand-800);
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(43, 27, 84, 0.06);
  transition: all 0.22s cubic-bezier(0.4, 0, 0.2, 1);
}

.brands-scroll-btn:hover {
  background: var(--brand-700);
  color: var(--white);
  border-color: var(--brand-700);
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(83, 54, 168, 0.25);
}

.brands-scroll-btn:active {
  transform: translateY(0);
}

.brands-scroll-wrapper {
  position: relative;
  width: 100%;
}

.brands-scroll-track {
  display: flex;
  gap: 20px;
  overflow-x: auto;
  scroll-behavior: smooth;
  scroll-snap-type: x mandatory;
  padding: 8px 4px 22px;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: thin;
  scrollbar-color: var(--brand-300) #EDE8F7;
}

.brands-scroll-track::-webkit-scrollbar {
  height: 8px;
}

.brands-scroll-track::-webkit-scrollbar-track {
  background: #EDE8F7;
  border-radius: 999px;
}

.brands-scroll-track::-webkit-scrollbar-thumb {
  background: var(--brand-300);
  border-radius: 999px;
  transition: background 0.2s;
}

.brands-scroll-track::-webkit-scrollbar-thumb:hover {
  background: var(--brand-600);
}

.mobile-brand-card {
  flex: 0 0 290px;
  width: 290px;
  scroll-snap-align: start;
  background: var(--white);
  border: 1px solid var(--border);
  border-radius: 18px;
  padding: 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  box-shadow: 0 4px 16px rgba(43, 27, 84, 0.04);
  transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  overflow: hidden;
}

.mobile-brand-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 14px 30px rgba(43, 27, 84, 0.12);
  border-color: var(--brand-400);
}

.brand-card-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 16px;
}

.brand-logo-badge {
  width: 50px;
  height: 50px;
  border-radius: 13px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
  flex-shrink: 0;
  transition: transform 0.22s ease;
}

.mobile-brand-card:hover .brand-logo-badge {
  transform: scale(1.08);
}

.brand-category-pill {
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.4px;
  text-transform: uppercase;
  padding: 4px 10px;
  border-radius: 999px;
  background: var(--brand-50);
  color: var(--brand-700);
  border: 1px solid var(--brand-200);
}

.brand-card-body {
  flex-grow: 1;
  margin-bottom: 18px;
}

.brand-card-name {
  font-size: 1.25rem;
  font-weight: 800;
  color: var(--text-strong);
  margin: 0 0 6px;
  letter-spacing: -0.3px;
}

.brand-card-tagline {
  font-size: 0.85rem;
  color: var(--text-muted);
  margin: 0 0 14px;
  line-height: 1.45;
}

.brand-models-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}

.brand-model-chip {
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--text-body);
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 3px 8px;
  border-radius: 6px;
}

.brand-perks-box {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 9px 12px;
  background: #FAF8FF;
  border: 1px dashed var(--brand-200);
  border-radius: 10px;
}

.brand-perk-icon {
  color: var(--brand-600);
  font-weight: 900;
  font-size: 0.85rem;
  line-height: 1.2;
}

.brand-perk-text {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-900);
  line-height: 1.35;
}

.brand-card-footer {
  margin-top: auto;
  border-top: 1px solid #F0EBF8;
  padding-top: 13px;
}

.brand-card-action {
  display: inline-flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  font-size: 0.86rem;
  font-weight: 700;
  color: var(--brand-700);
  text-decoration: none;
  transition: all 0.18s ease;
}

.brand-card-action:hover {
  color: var(--brand-900);
  transform: translateX(2px);
}

.brands-scroll-hint {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  margin-top: 10px;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text-muted);
}

.brands-scroll-hint svg {
  animation: pulseX 1.8s ease-in-out infinite;
}

@keyframes pulseX {
  0%, 100% { transform: translateX(0); }
  50% { transform: translateX(6px); }
}

@media (max-width: 768px) {
  .brands-section {
    padding: 44px 0 52px;
  }
  .mobile-brand-card {
    flex: 0 0 260px;
    width: 260px;
    padding: 18px;
  }
  .brands-scroll-controls {
    display: none;
  }
}
'''

if '.brands-section' not in css:
    css += '\n' + brands_css
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("Added brands_css to css/style.css!")
else:
    print("brands_css already in css/style.css!")


# ==============================================================================
# 2. UPDATE js/app.js:
#    - Add 'brands' to var sections in HeaderController
#    - Add $scope.mobileBrands and scroll functions in HomeController
# ==============================================================================
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Update sections array in HeaderController
old_sections = "var sections = ['faq', 'roles', 'services', 'hero'];"
new_sections = "var sections = ['faq', 'roles', 'why-partner', 'brands', 'services', 'hero'];"
if old_sections in app_js:
    app_js = app_js.replace(old_sections, new_sections)
    print("Updated sections array in HeaderController!")

# Add brands data and controls in HomeController
brands_js_block = '''
    // Top Mobile Brands with SVGs and details for horizontal scrolling
    var rawBrands = [
      {
        id: 'apple',
        name: 'Apple',
        badge: 'Premium Flagship',
        tagline: 'iPhone 16 Pro · 15 · SE Ecosystem',
        popularModels: ['iPhone 16 Pro', 'iPhone 15', 'iPhone 14'],
        perk: 'Instant Recharges & Apple Store Cards',
        bgGradient: 'linear-gradient(135deg, #1c1c1e 0%, #000000 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.37c.62-.75 1.04-1.8 0.92-2.85-.9.04-2 .6-2.65 1.34-.56.63-.99 1.68-.86 2.69 1.01.08 2.02-.51 2.59-1.18z"/></svg>'
      },
      {
        id: 'samsung',
        name: 'Samsung',
        badge: 'Global #1',
        tagline: 'Galaxy S25 Ultra · Z Fold6 · A-Series',
        popularModels: ['Galaxy S24 Ultra', 'Z Flip6', 'Galaxy A55'],
        perk: 'Galaxy AI Support & High Demand Plans',
        bgGradient: 'linear-gradient(135deg, #0c2340 0%, #1428a0 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 4h10a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><circle cx="12" cy="17" r="1" fill="currentColor"/><line x1="10" y1="8" x2="14" y2="8"/></svg>'
      },
      {
        id: 'oneplus',
        name: 'OnePlus',
        badge: 'Fast & Smooth',
        tagline: 'OnePlus 12 · 12R · Nord 4 5G',
        popularModels: ['OnePlus 12', 'Nord CE4', 'OnePlus Open'],
        perk: '100W SuperVOOC & 5G Data Add-ons',
        bgGradient: 'linear-gradient(135deg, #b80512 0%, #eb0028 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M2 3h20v18H2V3zm18 16V5H4v14h16zM8 7h2v10H8V7zm4 4h4v2h-4v-2zm1-3h2v8h-2V8z"/></svg>'
      },
      {
        id: 'xiaomi',
        name: 'Xiaomi',
        badge: 'Best Seller',
        tagline: 'Xiaomi 14 · Redmi Note 13 Pro+ · HyperOS',
        popularModels: ['Xiaomi 14', 'Redmi Note 13', 'Redmi 13 5G'],
        perk: 'Leica Optics & Maximum Counter Volume',
        bgGradient: 'linear-gradient(135deg, #e65100 0%, #ff6900 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="15.5" font-family="system-ui, sans-serif" font-size="10" font-weight="900" text-anchor="middle" fill="currentColor">mi</text></svg>'
      },
      {
        id: 'google-pixel',
        name: 'Google Pixel',
        badge: 'Pure Google AI',
        tagline: 'Pixel 9 Pro · 8a · Tensor G4 AI',
        popularModels: ['Pixel 9 Pro XL', 'Pixel 9', 'Pixel 8a'],
        perk: 'Gemini Assistant & Studio Pro Photography',
        bgGradient: 'linear-gradient(135deg, #1a73e8 0%, #4285f4 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#ffffff" d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm4.8 11.2h-4.8v-2.4h7.1a7.4 7.4 0 0 1-7.1 6 7.2 7.2 0 1 1 5.1-12.3l-1.7 1.7A4.8 4.8 0 1 0 12 16.8a4.8 4.8 0 0 0 4.8-3.6z"/></svg>'
      },
      {
        id: 'vivo',
        name: 'Vivo',
        badge: 'ZEISS Optics',
        tagline: 'Vivo X100 Pro · V40 5G · T3 Ultra',
        popularModels: ['Vivo X100', 'V40 Pro', 'T3x 5G'],
        perk: 'Studio Portraits & Ultra-Long Battery Life',
        bgGradient: 'linear-gradient(135deg, #0d47a1 0%, #2979ff 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="11" font-weight="900" font-style="italic" text-anchor="middle">vivo</text></svg>'
      },
      {
        id: 'oppo',
        name: 'Oppo',
        badge: 'Portrait Expert',
        tagline: 'Find X7 Ultra · Reno 12 Pro 5G · ColorOS',
        popularModels: ['Reno 12 Pro', 'Find N3 Flip', 'F27 Pro+'],
        perk: 'AI Portrait Eraser & Rapid Flash Charge',
        bgGradient: 'linear-gradient(135deg, #004d40 0%, #00897b 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="11" font-weight="900" text-anchor="middle">oppo</text></svg>'
      },
      {
        id: 'realme',
        name: 'Realme',
        badge: 'Youth Flagship',
        tagline: 'Realme GT 6 · 13 Pro+ · Narzo 70 Turbo',
        popularModels: ['GT 6 5G', '13 Pro+ 5G', 'Narzo 70'],
        perk: 'Snapdragon 8s Gen 3 & Sony LYT Sensor',
        bgGradient: 'linear-gradient(135deg, #d84315 0%, #ff8f00 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><text x="12" y="16.5" font-family="system-ui, sans-serif" font-size="13" font-weight="900" text-anchor="middle">r</text></svg>'
      },
      {
        id: 'motorola',
        name: 'Motorola',
        badge: 'Clean Android',
        tagline: 'Edge 50 Ultra · Razr 50 Ultra · Moto G85',
        popularModels: ['Razr 50 Ultra', 'Edge 50 Pro', 'G85 5G'],
        perk: 'Pantone Curated Colors & Moto AI Suite',
        bgGradient: 'linear-gradient(135deg, #002244 0%, #004080 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M7 15l2.5-6L12 13l2.5-4L17 15"/></svg>'
      },
      {
        id: 'nothing',
        name: 'Nothing',
        badge: 'Design Icon',
        tagline: 'Phone (2) · Phone (2a) Plus · CMF Phone 1',
        popularModels: ['Phone 2a Plus', 'Phone 2', 'CMF Phone 1'],
        perk: 'Glyph Matrix Interface & Minimalist UI',
        bgGradient: 'linear-gradient(135deg, #18181b 0%, #27272a 100%)',
        textColor: '#ffffff',
        svg: '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><circle cx="8" cy="8" r="2"/><circle cx="16" cy="8" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="8" cy="16" r="2"/><circle cx="16" cy="16" r="2"/></svg>'
      },
      {
        id: 'iqoo',
        name: 'iQOO',
        badge: 'Gaming Power',
        tagline: 'iQOO 12 5G · Neo 9 Pro · Z9s Pro',
        popularModels: ['iQOO 12 5G', 'Neo 9 Pro', 'Z9s 5G'],
        perk: 'Supercomputing Q1 Chip & 144FPS Gaming',
        bgGradient: 'linear-gradient(135deg, #bf360c 0%, #e65100 100%)',
        textColor: '#ffffff',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="10" font-weight="900" font-style="italic" text-anchor="middle">iQOO</text></svg>'
      },
      {
        id: 'poco',
        name: 'POCO',
        badge: 'Disruptive Speed',
        tagline: 'POCO F6 Pro · X6 Pro 5G · M6 Plus',
        popularModels: ['POCO F6 5G', 'X6 Pro', 'M6 Pro 5G'],
        perk: 'WildBoost 3.0 & Flagship Chip Performance',
        bgGradient: 'linear-gradient(135deg, #e5a800 0%, #ffcc00 100%)',
        textColor: '#1a1a1a',
        svg: '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><text x="12" y="16" font-family="system-ui, sans-serif" font-size="10" font-weight="900" text-anchor="middle">POCO</text></svg>'
      }
    ];

    $scope.mobileBrands = rawBrands.map(function (b) {
      var copy = angular.copy(b);
      copy.trustedSvg = $sce.trustAsHtml(b.svg);
      return copy;
    });

    $scope.scrollBrandsLeft = function () {
      var el = document.getElementById('brands-scroll-track');
      if (el) {
        el.scrollBy({ left: -320, behavior: 'smooth' });
      }
    };

    $scope.scrollBrandsRight = function () {
      var el = document.getElementById('brands-scroll-track');
      if (el) {
        el.scrollBy({ left: 320, behavior: 'smooth' });
      }
    };
'''

if '$scope.mobileBrands' not in app_js:
    target_pos = app_js.find("$scope.openEnquiryModal = function (pkg, $event) {")
    if target_pos != -1:
        app_js = app_js[:target_pos] + brands_js_block + '\n    ' + app_js[target_pos:]
        with open('js/app.js', 'w', encoding='utf-8') as f:
            f.write(app_js)
        print("Added $scope.mobileBrands to HomeController in js/app.js!")
    else:
        print("Error: Could not locate openEnquiryModal in js/app.js")
else:
    print("$scope.mobileBrands already in js/app.js!")


# ==============================================================================
# 3. UPDATE views/home.html
# ==============================================================================
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

brands_section_html = '''<!-- ==========================================================================
     3.5 MOBILE BRANDS SHOWCASE (Horizontal Scrolling Section)
     ========================================================================== -->
<section id="brands" class="brands-section" aria-labelledby="brands-heading">
  <span id="mobile-brands" style="position: absolute; top: -80px; visibility: hidden;"></span>
  <div class="container">
    <div class="brands-header-row">
      <div class="brands-header-text">
        <span class="section-eyebrow">SMARTPHONE BRANDS</span>
        <h2 id="brands-heading" class="section-title" style="margin-bottom: 8px;">Top Mobile Brands</h2>
        <p class="section-subtitle" style="margin: 0;">
          Explore leading smartphone brands supported across our partner counters for recharges, data packs, device warranties, and gift vouchers.
        </p>
      </div>
      <div class="brands-scroll-controls" aria-label="Brands Carousel Controls">
        <button type="button" class="brands-scroll-btn btn-prev" ng-click="scrollBrandsLeft()" aria-label="Scroll left">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="15 18 9 12 15 6"></polyline></svg>
        </button>
        <button type="button" class="brands-scroll-btn btn-next" ng-click="scrollBrandsRight()" aria-label="Scroll right">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
        </button>
      </div>
    </div>

    <!-- Horizontal Scrolling Brands Track -->
    <div class="brands-scroll-wrapper">
      <div class="brands-scroll-track" id="brands-scroll-track" role="region" aria-label="Mobile Brands Showcase">
        <div class="mobile-brand-card" ng-repeat="brand in mobileBrands track by brand.id">
          <div class="brand-card-top">
            <div class="brand-logo-badge" ng-style="{'background': brand.bgGradient, 'color': brand.textColor || '#ffffff'}">
              <span ng-bind-html="brand.trustedSvg"></span>
            </div>
            <span class="brand-category-pill">{{brand.badge}}</span>
          </div>

          <div class="brand-card-body">
            <h3 class="brand-card-name">{{brand.name}}</h3>
            <p class="brand-card-tagline">{{brand.tagline}}</p>

            <div class="brand-models-row">
              <span class="brand-model-chip" ng-repeat="model in brand.popularModels">{{model}}</span>
            </div>

            <div class="brand-perks-box">
              <span class="brand-perk-icon">&#10003;</span>
              <span class="brand-perk-text">{{brand.perk}}</span>
            </div>
          </div>

          <div class="brand-card-footer">
            <a ng-click="scrollToAnchor('contact', $event)" href="#contact" class="brand-card-action">
              <span>Connect for Offers</span>
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
            </a>
          </div>
        </div>
      </div>
    </div>

    <!-- Scroll hint for touch / mouse -->
    <div class="brands-scroll-hint">
      <span>Scroll or swipe horizontally to explore all brands</span>
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
    </div>
  </div>
</section>
'''

if 'id="brands"' not in home_html:
    # Insert right before travel-teaser section
    marker = '<!-- ==========================================================================\n     4. POPULAR HOLIDAY PACKAGES'
    if marker in home_html:
        home_html = home_html.replace(marker, brands_section_html + '\n\n' + marker)
        with open('views/home.html', 'w', encoding='utf-8') as f:
            f.write(home_html)
        print("Inserted brands section into views/home.html!")
    else:
        # fallback search for id="travel-teaser"
        marker2 = '<section id="travel-teaser"'
        if marker2 in home_html:
            home_html = home_html.replace(marker2, brands_section_html + '\n\n' + marker2)
            with open('views/home.html', 'w', encoding='utf-8') as f:
                f.write(home_html)
            print("Inserted brands section into views/home.html via marker2!")
        else:
            print("Error: Could not locate insertion point in views/home.html")
else:
    print("Brands section already in views/home.html!")


# ==============================================================================
# 4. UPDATE index.html:
#    - Add 'Brands' link in desktop header nav
#    - Add 'Brands' link in mobile nav drawer
#    - Add 'Mobile Brands' in footer
#    - Synchronize inline template views/home.html
# ==============================================================================
with open('index.html', 'r', encoding='utf-8') as f:
    idx_html = f.read()

# 4.1 Desktop Nav:
old_desktop_nav = '''          <li>
            <a ng-click="scrollToAnchor('services', $event)" href="#services" class="nav-link" ng-class="{'is-active': isActive('/', 'services')}">Services</a>
          </li>

          <!-- Travel Nav Item (Plain Link, No Dropdown) -->'''

new_desktop_nav = '''          <li>
            <a ng-click="scrollToAnchor('services', $event)" href="#services" class="nav-link" ng-class="{'is-active': isActive('/', 'services')}">Services</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('brands', $event)" href="#brands" class="nav-link" ng-class="{'is-active': isActive('/', 'brands')}">Brands</a>
          </li>

          <!-- Travel Nav Item (Plain Link, No Dropdown) -->'''

if old_desktop_nav in idx_html:
    idx_html = idx_html.replace(old_desktop_nav, new_desktop_nav)
    print("Added Brands to desktop nav in index.html!")
elif 'scrollToAnchor(\'brands\'' in idx_html:
    print("Brands already in desktop nav!")
else:
    print("Warning: Could not match old_desktop_nav exactly")

# 4.2 Mobile Nav Drawer:
old_mobile_nav = '''        <li><a ng-click="scrollToAnchor('services', $event); closeMobileMenu()" href="#services" style="color: var(--text-strong); text-decoration: none;">Services</a></li>
        <li><a href="#/travel" ng-click="closeMobileMenu()" style="color: var(--text-strong); text-decoration: none;">Travel</a></li>'''

new_mobile_nav = '''        <li><a ng-click="scrollToAnchor('services', $event); closeMobileMenu()" href="#services" style="color: var(--text-strong); text-decoration: none;">Services</a></li>
        <li><a ng-click="scrollToAnchor('brands', $event); closeMobileMenu()" href="#brands" style="color: var(--text-strong); text-decoration: none;">Brands</a></li>
        <li><a href="#/travel" ng-click="closeMobileMenu()" style="color: var(--text-strong); text-decoration: none;">Travel</a></li>'''

if old_mobile_nav in idx_html:
    idx_html = idx_html.replace(old_mobile_nav, new_mobile_nav)
    print("Added Brands to mobile drawer nav in index.html!")
elif 'scrollToAnchor(\'brands\', $event); closeMobileMenu()' in idx_html:
    print("Brands already in mobile drawer nav!")
else:
    print("Warning: Could not match old_mobile_nav exactly")

# 4.3 Footer Nav:
old_footer_nav = '''            <li><a href="#/" class="footer-nav-link" ng-click="scrollToTop()"><span class="footer-chevron">&rsaquo;</span> Home</a></li>
            <li><a ng-click="scrollToAnchor('why-partner', $event)" href="#why-partner" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> About Lavira</a></li>'''

new_footer_nav = '''            <li><a href="#/" class="footer-nav-link" ng-click="scrollToTop()"><span class="footer-chevron">&rsaquo;</span> Home</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Services</a></li>
            <li><a ng-click="scrollToAnchor('brands', $event)" href="#brands" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Brands</a></li>
            <li><a ng-click="scrollToAnchor('why-partner', $event)" href="#why-partner" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> About Quirky Quest</a></li>'''

if old_footer_nav in idx_html:
    idx_html = idx_html.replace(old_footer_nav, new_footer_nav)
    print("Added Brands to footer nav in index.html!")
else:
    # Alternative check
    old_footer_nav_alt = '''            <li><a href="#/" class="footer-nav-link" ng-click="scrollToTop()"><span class="footer-chevron">&rsaquo;</span> Home</a></li>'''
    if old_footer_nav_alt in idx_html and 'href="#brands"' not in idx_html[idx_html.find('footer-links-list'):]:
        idx_html = idx_html.replace(
            old_footer_nav_alt,
            old_footer_nav_alt + '\n            <li><a ng-click="scrollToAnchor(\'brands\', $event)" href="#brands" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Brands</a></li>'
        )
        print("Added Brands to footer nav via alt pattern!")

# 4.4 Synchronize views/home.html into inline template in index.html:
tpl_start_marker = '<script type="text/ng-template" id="views/home.html">'
tpl_end_marker = '</script>'

tpl_start = idx_html.find(tpl_start_marker)
if tpl_start != -1:
    content_after_start = idx_html[tpl_start + len(tpl_start_marker):]
    tpl_end = content_after_start.find(tpl_end_marker)
    if tpl_end != -1:
        with open('views/home.html', 'r', encoding='utf-8') as f:
            fresh_home_content = f.read()
        idx_html = (
            idx_html[:tpl_start + len(tpl_start_marker)]
            + '\n'
            + fresh_home_content
            + '\n  '
            + content_after_start[tpl_end:]
        )
        print("Synchronized inline views/home.html into index.html!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx_html)

print("Saved index.html!")
print("All mobile brands updates applied successfully!")

