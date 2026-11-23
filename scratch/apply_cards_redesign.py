import re

def update_views_home():
    with open('views/home.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Services grid markup in views/home.html
    old_services_grid = '''    <!-- 10-Card Responsive Grid -->
    <div class="services-grid-wrapper">
      <div
        ng-repeat="service in services"
        class="service-grid-card-wrap"
        ng-class="{'service-featured-wide': service.isFeatured}"
      >
        <div class="service-grid-card" ng-click="onServiceClick(service, $event)">
          <div class="service-card-top">
            <div class="service-icon-box" ng-bind-html="service.iconSvg"></div>
            <span ng-if="service.isFeatured" class="service-chip-pill">NEW SERVICE</span>
          </div>

          <h3 class="service-card-title">{{service.title}}</h3>
          <p class="service-card-tagline" style="font-size: 0.85rem; color: var(--brand-600); font-weight: 600; margin-bottom: 8px;">{{service.tagline}}</p>
          <p class="service-card-desc">{{service.description}}</p>

          <div ng-if="service.chips" class="service-featured-chips">
            <span ng-repeat="chip in service.chips" class="service-chip-pill">{{chip}}</span>
          </div>

          <div class="service-card-stats" style="margin-top: 18px; border-top: 1px solid var(--border); padding-top: 12px; display: flex; justify-content: space-between;">
            <div>
              <span style="font-size: 0.72rem; color: var(--text-muted); display: block;">{{service.stat1.label}}</span>
              <strong style="font-size: 0.85rem; color: var(--text-strong);">{{service.stat1.value}}</strong>
            </div>
            <div style="text-align: right;">
              <span style="font-size: 0.72rem; color: var(--text-muted); display: block;">{{service.stat2.label}}</span>
              <strong style="font-size: 0.85rem; color: var(--text-strong);">{{service.stat2.value}}</strong>
            </div>
          </div>

          <div style="margin-top: 16px;">
            <a ng-if="service.link" href="{{service.link}}" class="btn btn-secondary btn-sm" style="width: 100%; text-align: center;">
              Learn More &rarr;
            </a>
            <button ng-if="!service.link" type="button" class="btn btn-secondary btn-sm" style="width: 100%;">
              Enquire Now &rarr;
            </button>
          </div>
        </div>
      </div>
    </div>'''

    new_services_grid = '''    <!-- 10-Card Responsive Grid (All Equal Size, Same UI & Typography) -->
    <div class="services-grid-wrapper">
      <div
        ng-repeat="service in services"
        class="service-grid-card-wrap"
      >
        <div class="service-grid-card" ng-click="onServiceClick(service, $event)">
          <div class="service-card-top">
            <div class="service-icon-box" ng-bind-html="service.iconSvg"></div>
          </div>

          <h3 class="service-card-title">{{service.title}}</h3>
          <p class="service-card-tagline">{{service.tagline}}</p>
          <p class="service-card-desc">{{service.description}}</p>

          <div class="service-card-stats">
            <div class="service-stat-col">
              <span class="service-stat-label">{{service.stat1.label}}</span>
              <strong class="service-stat-value">{{service.stat1.value}}</strong>
            </div>
            <div class="service-stat-col service-stat-right">
              <span class="service-stat-label">{{service.stat2.label}}</span>
              <strong class="service-stat-value">{{service.stat2.value}}</strong>
            </div>
          </div>

          <div class="service-card-action">
            <button type="button" class="btn btn-secondary btn-sm service-action-btn">
              Enquire Now &rarr;
            </button>
          </div>
        </div>
      </div>
    </div>'''

    if old_services_grid in content:
        content = content.replace(old_services_grid, new_services_grid)
        print('Updated services-grid-wrapper in views/home.html!')
    else:
        # Regex replacement if whitespace differences
        content = re.sub(r'<!-- 10-Card Responsive Grid -->\s*<div class="services-grid-wrapper">.*?</div>\s*</div>\s*</div>\s*</section>', new_services_grid + '\n  </div>\n</section>', content, flags=re.DOTALL)
        print('Regex updated services-grid-wrapper in views/home.html!')

    # 2. Update Why Lavira section to 6 equal cards
    old_why_grid = '''    <!-- Bento Grid (2 Large Tiles + 4 Small Tiles) -->
    <div class="bento-grid-wrapper">
      <!-- Tile 1 (Large) -->
      <div class="bento-card bento-large">
        <div class="service-icon-box" style="margin-bottom: 16px;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
        </div>
        <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 8px;">Many Services, One Unified Platform</h3>
        <p style="color: var(--text-body); font-size: 0.95rem;">Offer mobile recharges, utility bill payments, curated holiday travel packages, and digital gift cards through a single clean dashboard.</p>
      </div>

      <!-- Tile 2 (Large) -->
      <div class="bento-card bento-large">
        <div class="service-icon-box" style="margin-bottom: 16px;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="m16 8-8 8"/><path d="M9 8h.01"/><path d="M15 16h.01"/></svg>
        </div>
        <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 8px;">Transparent Commission on Every Transaction</h3>
        <p style="color: var(--text-body); font-size: 0.95rem;">Boost your retail revenue with upfront commission slabs, instant wallet credits on successful operations, and zero hidden deductions.</p>
      </div>

      <!-- Tile 3 (Small) -->
      <div class="bento-card bento-small">
        <h3 style="font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;">Single Wallet Simplicity</h3>
        <p style="color: var(--text-body); font-size: 0.88rem;">Top up your business balance via UPI or bank transfer to power every service seamlessly without multiple lock-ins.</p>
      </div>

      <!-- Tile 4 (Small) -->
      <div class="bento-card bento-small">
        <h3 style="font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;">Paperless Digital Onboarding</h3>
        <p style="color: var(--text-body); font-size: 0.88rem;">Complete verification online with prompt KYC guidance and start serving customers within 1 to 2 business days.</p>
      </div>

      <!-- Tile 5 (Small) -->
      <div class="bento-card bento-small">
        <h3 style="font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;">Real-Time Business Reports</h3>
        <p style="color: var(--text-body); font-size: 0.88rem;">Track transaction status, sales volume, customer inquiries, and earned commissions with instant downloadable summaries.</p>
      </div>

      <!-- Tile 6 (Small) -->
      <div class="bento-card bento-small">
        <h3 style="font-size: 1.1rem; font-weight: 700; margin-bottom: 6px;">Dedicated Partner Desk</h3>
        <p style="color: var(--text-body); font-size: 0.88rem;">Get prompt human assistance for operational queries, reconciliation checks, and booking support from our specialized desk.</p>
      </div>
    </div>'''

    new_why_grid = '''    <!-- Why Lavira Grid (6 Equal-sized Cards, Same Size, Same UI) -->
    <div class="why-grid-wrapper">
      <!-- Card 1 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>
        </div>
        <h3 class="why-card-title">Many Services, One Unified Platform</h3>
        <p class="why-card-desc">Offer mobile recharges, utility bill payments, curated holiday travel packages, and digital gift cards through a single clean dashboard.</p>
      </div>

      <!-- Card 2 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="m16 8-8 8"/><path d="M9 8h.01"/><path d="M15 16h.01"/></svg>
        </div>
        <h3 class="why-card-title">Transparent Commission on Every Transaction</h3>
        <p class="why-card-desc">Boost your retail revenue with upfront commission slabs, instant wallet credits on successful operations, and zero hidden deductions.</p>
      </div>

      <!-- Card 3 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M7 15h0"/><path d="M2 9.5h20"/></svg>
        </div>
        <h3 class="why-card-title">Single Wallet Simplicity</h3>
        <p class="why-card-desc">Top up your business balance via UPI or bank transfer to power every service seamlessly without multiple lock-ins.</p>
      </div>

      <!-- Card 4 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
        </div>
        <h3 class="why-card-title">Paperless Digital Onboarding</h3>
        <p class="why-card-desc">Complete verification online with prompt KYC guidance and start serving customers within 1 to 2 business days.</p>
      </div>

      <!-- Card 5 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
        </div>
        <h3 class="why-card-title">Real-Time Business Reports</h3>
        <p class="why-card-desc">Track transaction status, sales volume, customer inquiries, and earned commissions with instant downloadable summaries.</p>
      </div>

      <!-- Card 6 -->
      <div class="why-card">
        <div class="why-icon-box">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5Zm0 0a9 9 0 1 1 18 0m0 0v5a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3Z"/></svg>
        </div>
        <h3 class="why-card-title">Dedicated Partner Desk</h3>
        <p class="why-card-desc">Get prompt human assistance for operational queries, reconciliation checks, and booking support from our specialized desk.</p>
      </div>
    </div>'''

    if old_why_grid in content:
        content = content.replace(old_why_grid, new_why_grid)
        print('Updated why-partner grid in views/home.html!')
    else:
        content = re.sub(r'<!-- Bento Grid.*?</div>\s*</div>\s*</section>', new_why_grid + '\n  </div>\n</section>', content, flags=re.DOTALL)
        print('Regex updated why-partner grid in views/home.html!')

    with open('views/home.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/home.html saved!')

def update_css():
    with open('css/style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    new_css_rules = '''
/* ==========================================================================
   SERVICES & WHY LAVIRA CARDS REDESIGN: Uniform Size, UI, Icons & Animations
   ========================================================================== */

/* 1. Services Grid - 10 Equal Sized Cards (5x2 on Desktop >= 1200px) */
.services-grid-wrapper {
  display: grid !important;
  grid-template-columns: repeat(5, 1fr) !important;
  gap: 20px !important;
}

@media (max-width: 1280px) {
  .services-grid-wrapper {
    grid-template-columns: repeat(3, 1fr) !important;
    gap: 20px !important;
  }
}

@media (max-width: 900px) {
  .services-grid-wrapper {
    grid-template-columns: repeat(2, 1fr) !important;
    gap: 16px !important;
  }
}

@media (max-width: 580px) {
  .services-grid-wrapper {
    grid-template-columns: 1fr !important;
    gap: 16px !important;
  }
}

.service-grid-card-wrap {
  grid-column: span 1 !important;
  display: flex !important;
}

.service-grid-card {
  width: 100% !important;
  background: var(--white) !important;
  border: 1px solid var(--border) !important;
  border-radius: 20px !important;
  box-shadow: var(--shadow-soft) !important;
  padding: 22px 20px !important;
  display: flex !important;
  flex-direction: column !important;
  height: 100% !important;
  box-sizing: border-box !important;
  position: relative !important;
  cursor: pointer !important;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease, border-color 0.25s ease !important;
}

.service-grid-card:hover {
  transform: translateY(-6px) !important;
  box-shadow: 0 16px 36px rgba(83, 54, 168, 0.12) !important;
  border-color: var(--brand-400) !important;
}

.service-card-top {
  display: flex !important;
  align-items: center !important;
  margin-bottom: 14px !important;
}

.service-icon-box {
  width: 44px !important;
  height: 44px !important;
  min-width: 44px !important;
  min-height: 44px !important;
  border-radius: 12px !important;
  background: var(--brand-50) !important;
  border: 1px solid var(--brand-100) !important;
  color: var(--brand-600) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  box-shadow: 0 2px 6px rgba(83, 54, 168, 0.05) !important;
  transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.service-icon-box svg {
  width: 22px !important;
  height: 22px !important;
}

.service-grid-card:hover .service-icon-box {
  background: var(--brand-600) !important;
  border-color: var(--brand-600) !important;
  color: #FFFFFF !important;
  transform: scale(1.08) !important;
  box-shadow: 0 6px 16px rgba(83, 54, 168, 0.25) !important;
}

.service-card-title {
  font-family: var(--font-heading) !important;
  font-size: 1.05rem !important;
  font-weight: 800 !important;
  color: var(--text-strong) !important;
  margin: 0 0 4px 0 !important;
  line-height: 1.3 !important;
}

.service-card-tagline {
  font-size: 0.78rem !important;
  color: var(--brand-600) !important;
  font-weight: 600 !important;
  margin: 0 0 8px 0 !important;
  line-height: 1.35 !important;
  min-height: 32px !important;
}

.service-card-desc {
  font-size: 0.82rem !important;
  color: var(--text-body) !important;
  line-height: 1.5 !important;
  margin: 0 0 14px 0 !important;
  flex: 1 1 auto !important;
}

.service-card-stats {
  margin-top: auto !important;
  border-top: 1px solid var(--border) !important;
  padding-top: 10px !important;
  display: flex !important;
  justify-content: space-between !important;
  gap: 8px !important;
}

.service-stat-col {
  flex: 1 !important;
}

.service-stat-right {
  text-align: right !important;
}

.service-stat-label {
  font-size: 0.68rem !important;
  color: var(--text-muted) !important;
  display: block !important;
  font-weight: 700 !important;
  letter-spacing: 0.04em !important;
  text-transform: uppercase !important;
}

.service-stat-value {
  font-size: 0.8rem !important;
  color: var(--text-strong) !important;
  display: block !important;
  white-space: nowrap !important;
  overflow: hidden !important;
  text-overflow: ellipsis !important;
}

.service-card-action {
  margin-top: 12px !important;
}

.service-action-btn {
  width: 100% !important;
  text-align: center !important;
  border-radius: 999px !important;
  padding: 7px 14px !important;
  font-size: 0.82rem !important;
  font-weight: 600 !important;
  background: var(--surface) !important;
  color: var(--brand-700) !important;
  border: 1px solid var(--border) !important;
  transition: all 0.25s ease !important;
}

.service-grid-card:hover .service-action-btn {
  background: var(--brand-600) !important;
  color: #FFFFFF !important;
  border-color: var(--brand-600) !important;
}

/* 2. WHY LAVIRA - 6 Equal Sized Cards (3x2 on Desktop) */
.why-grid-wrapper,
.bento-grid-wrapper {
  display: grid !important;
  grid-template-columns: repeat(3, 1fr) !important;
  gap: 24px !important;
}

@media (max-width: 992px) {
  .why-grid-wrapper,
  .bento-grid-wrapper {
    grid-template-columns: repeat(2, 1fr) !important;
    gap: 20px !important;
  }
}

@media (max-width: 600px) {
  .why-grid-wrapper,
  .bento-grid-wrapper {
    grid-template-columns: 1fr !important;
    gap: 16px !important;
  }
}

.why-card,
.bento-card {
  grid-column: span 1 !important;
  background: var(--white) !important;
  border: 1px solid var(--border) !important;
  border-radius: 20px !important;
  padding: 28px !important;
  box-shadow: var(--shadow-soft) !important;
  display: flex !important;
  flex-direction: column !important;
  height: 100% !important;
  box-sizing: border-box !important;
  transition: transform 0.3s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.3s ease, border-color 0.25s ease !important;
}

.why-card:hover,
.bento-card:hover {
  transform: translateY(-6px) !important;
  box-shadow: 0 16px 36px rgba(83, 54, 168, 0.12) !important;
  border-color: var(--brand-300) !important;
}

.why-icon-box {
  width: 48px !important;
  height: 48px !important;
  min-width: 48px !important;
  min-height: 48px !important;
  border-radius: 14px !important;
  background: var(--brand-50) !important;
  border: 1px solid var(--brand-100) !important;
  color: var(--brand-600) !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  margin-bottom: 18px !important;
  box-shadow: 0 2px 6px rgba(83, 54, 168, 0.05) !important;
  transition: all 0.3s ease !important;
}

.why-card:hover .why-icon-box {
  background: var(--brand-600) !important;
  border-color: var(--brand-600) !important;
  color: #FFFFFF !important;
  transform: scale(1.08) !important;
  box-shadow: 0 6px 16px rgba(83, 54, 168, 0.25) !important;
}

.why-card-title {
  font-family: var(--font-heading) !important;
  font-size: 1.18rem !important;
  font-weight: 800 !important;
  color: var(--text-strong) !important;
  margin: 0 0 10px 0 !important;
  line-height: 1.3 !important;
}

.why-card-desc {
  font-size: 0.88rem !important;
  color: var(--text-body) !important;
  line-height: 1.55 !important;
  margin: 0 !important;
  flex: 1 !important;
}
'''

    css += new_css_rules
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print('css/style.css updated with uniform card redesign!')

def sync_index():
    with open('views/home.html', 'r', encoding='utf-8') as f:
        home_html = f.read()

    with open('index.html', 'r', encoding='utf-8') as f:
        idx = f.read()

    idx = re.sub(
        r'<script type="text/ng-template" id="views/home\.html">.*?</script>',
        '<script type="text/ng-template" id="views/home.html">\n' + home_html + '\n  </script>',
        idx,
        flags=re.DOTALL
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(idx)
    print('index.html synchronized with updated home view!')

if __name__ == '__main__':
    update_views_home()
    update_css()
    sync_index()

