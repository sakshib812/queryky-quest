import re

# ==============================================================================
# 1. Update js/app.js: RolesController & PartnerTickerController
# ==============================================================================
with open('js/app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Update RolesController with complete rolesList and selectedRoleId
roles_controller_code = """  // Roles Controller (Partner Network Tiers)
  app.controller('RolesController', ['$scope', '$rootScope', '$timeout', function ($scope, $rootScope, $timeout) {
    $scope.rolesList = [
      {
        id: 'whitelabel',
        label: 'Whitelabel',
        title: 'Complete Brand Ownership',
        tag: 'Full Brand Ownership',
        description: 'Deploy your own branded platform with customized portal URLs, bespoke app builds, and comprehensive multi-tier network margins.',
        bullets: [
          'Full web & Android white-label solution under your brand name',
          'Dedicated server instance with custom domains and SSL',
          'Set custom commission tiers and real-time ledger overrides',
          'Direct API integration and custom payment gateway setup'
        ],
        interestValue: 'Whitelabel',
        ctaLabel: 'Apply for Whitelabel'
      },
      {
        id: 'master-distributor',
        label: 'Master Distributor',
        title: 'Regional Network Authority',
        tag: 'Regional Network',
        description: 'Build and manage large distributor networks across multiple districts with consolidated ledgers and override earnings.',
        bullets: [
          'Appoint distributors and agents across state/district zones',
          'Bulk liquidity balance transfer with instant margin credits',
          'Real-time hierarchy reporting and commission reconciliation',
          'Dedicated key account manager and priority tech support'
        ],
        interestValue: 'Become a Master Distributor',
        ctaLabel: 'Apply as Master Distributor'
      },
      {
        id: 'distributor',
        label: 'Distributor',
        title: 'Local Channel Partner',
        tag: 'Local Distributor',
        description: 'Onboard and support retail outlets within your local market with real-time liquidity management.',
        bullets: [
          'Onboard local retailers, travel desks and general stores',
          'Instant float balance dispensing via unified wallet',
          'Earn recurring margin on every transaction across your counter network',
          'Free localized marketing collateral and digital training'
        ],
        interestValue: 'Become a Distributor',
        ctaLabel: 'Apply as Distributor'
      },
      {
        id: 'retailer',
        label: 'Retailer / Agent',
        title: 'Direct Customer Counter',
        tag: 'Storefront Counter',
        description: 'Offer bill payments, recharges, travel bookings and gift cards directly to walk-in consumers with instant margins.',
        bullets: [
          'Single unified wallet for 100+ services and billers',
          'High commission on mobile, DTH and holiday bookings',
          'Zero hardware lock-in — runs on smartphone, tablet or PC',
          'Instant digital receipts with SMS/WhatsApp confirmation'
        ],
        interestValue: 'Become a Retailer',
        ctaLabel: 'Start as Retailer'
      }
    ];

    $scope.roles = $scope.rolesList;
    $scope.selectedRoleId = 'retailer';
    $scope.activeRoleId = 'retailer';

    $scope.selectRole = function (roleId) {
      $scope.selectedRoleId = roleId;
      $scope.activeRoleId = roleId;
    };

    $scope.applyForRole = function (interestValue, $event) {
      if ($event) $event.preventDefault();
      $rootScope.$broadcast('prefillEnquiryInterest', interestValue || 'Become a Partner');
      var el = document.getElementById('contact');
      if (el) {
        el.scrollIntoView({ behavior: 'smooth' });
      }
    };

    $rootScope.$on('switchRoleTab', function (event, roleId) {
      $timeout(function () {
        $scope.selectedRoleId = roleId;
        $scope.activeRoleId = roleId;
      }, 0);
    });
  }]);"""

# Replace existing RolesController in js/app.js
pattern_roles = r'\s*// Roles Controller[\s\S]*?app\.controller\(\'RolesController\'[\s\S]*?\}\]\);'
if re.search(pattern_roles, app_js):
    app_js = re.sub(pattern_roles, '\n' + roles_controller_code, app_js, count=1)
    print("Replaced RolesController in js/app.js")
else:
    # fallback replace
    idx_rc = app_js.find("app.controller('RolesController'")
    if idx_rc != -1:
        idx_rc_end = app_js.find('}]);', idx_rc) + len('}]);')
        app_js = app_js[:idx_rc] + roles_controller_code + app_js[idx_rc_end:]
        print("Fallback replaced RolesController in js/app.js")

with open('js/app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)
print("Updated js/app.js")


# ==============================================================================
# 2. Update views/home.html: Ticker Marquees & Hero Video
# ==============================================================================
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

# Replace partner-ticker section with continuous marquees:
# Row 1: Who Can Partner With Us (scrolls LEFT)
# Row 2: Services we offer (scrolls RIGHT)
ticker_replacement = """<!-- ==========================================================================
     7. PARTNER TICKER & AUDIENCE SEGMENTS (Automated Continuous Scrolling Marquees)
     ========================================================================== -->
<section id="partner-ticker" class="ticker-section" ng-controller="PartnerTickerController" style="padding: 48px 0; background: var(--surface); overflow: hidden;">
  <div class="container">

    <!-- Row 1: Who Can Partner With Us (Scrolling LEFT) -->
    <div class="ticker-marquee-block" style="margin-bottom: 32px;">
      <span class="ticker-label" style="display: block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); margin-bottom: 14px; text-transform: uppercase;">
        WHO CAN PARTNER WITH US
      </span>
      <div class="ticker-marquee-viewport">
        <div class="ticker-track ticker-track-left">
          <span ng-repeat="chip in row1Chips" class="ticker-chip-themed chip-theme-lavender">
            {{chip}}
          </span>
          <!-- Duplicate for seamless infinite loop -->
          <span ng-repeat="chip in row1Chips" class="ticker-chip-themed chip-theme-lavender" aria-hidden="true">
            {{chip}}
          </span>
        </div>
      </div>
    </div>

    <!-- Row 2: Services we offer (Scrolling RIGHT) -->
    <div class="ticker-marquee-block">
      <span class="ticker-label" style="display: block; font-size: 0.75rem; font-weight: 700; letter-spacing: 0.8px; color: var(--brand-700); margin-bottom: 14px; text-transform: uppercase;">
        Services we offer
      </span>
      <div class="ticker-marquee-viewport">
        <div class="ticker-track ticker-track-right">
          <span ng-repeat="chip in row2Chips" class="ticker-chip-themed chip-theme-violet">
            {{chip.text}}
          </span>
          <!-- Duplicate for seamless infinite loop -->
          <span ng-repeat="chip in row2Chips" class="ticker-chip-themed chip-theme-violet" aria-hidden="true">
            {{chip.text}}
          </span>
        </div>
      </div>
    </div>

  </div>
</section>"""

pattern_ticker = r'<!-- =+\s*7\.\s*PARTNER TICKER[\s\S]*?<section id="partner-ticker"[\s\S]*?</section>'
if re.search(pattern_ticker, home_html):
    home_html = re.sub(pattern_ticker, ticker_replacement, home_html, count=1)
    print("Replaced partner-ticker in views/home.html")
else:
    # fallback
    s_idx = home_html.find('id="partner-ticker"')
    if s_idx != -1:
        s_start = home_html.rfind('<section', 0, s_idx)
        s_end = home_html.find('</section>', s_idx) + len('</section>')
        home_html = home_html[:s_start] + ticker_replacement + home_html[s_end:]
        print("Fallback replaced partner-ticker in views/home.html")

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_html)
print("Updated views/home.html")


# ==============================================================================
# 3. Update css/style.css: Ticker Marquees, Colors & Hero Video Visibility
# ==============================================================================
with open('css/style.css', 'r', encoding='utf-8') as f:
    css_text = f.read()

ticker_css = """

/* ==========================================================================
   AUTOMATED TICKER MARQUEES (Left & Right) & HERO VIDEO VISIBILITY
   ========================================================================== */

/* Hero Section: Transparent background so video is clearly visible */
.hero-section {
  position: relative !important;
  background: transparent !important;
  overflow: hidden !important;
}

.hero-video-bg-wrap {
  position: absolute !important;
  inset: 0 !important;
  width: 100% !important;
  height: 100% !important;
  z-index: 0 !important;
  overflow: hidden !important;
  pointer-events: none !important;
  background: #1A1230 !important;
}

.hero-bg-video {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: center !important;
  display: block !important;
  opacity: 1 !important;
}

/* Semi-transparent soft lavender wash: video shines through beautifully while text is clear */
.hero-video-overlay {
  position: absolute !important;
  inset: 0 !important;
  background: linear-gradient(135deg, rgba(246, 244, 252, 0.45) 0%, rgba(235, 227, 250, 0.35) 100%) !important;
  backdrop-filter: blur(1px) !important;
  z-index: 1 !important;
}

.hero-section .container.relative-z {
  position: relative !important;
  z-index: 2 !important;
}

/* Ticker Marquee Viewport & Tracks */
.ticker-marquee-viewport {
  width: 100%;
  overflow: hidden;
  position: relative;
  mask-image: linear-gradient(to right, transparent 0%, black 4%, black 96%, transparent 100%);
  -webkit-mask-image: linear-gradient(to right, transparent 0%, black 4%, black 96%, transparent 100%);
}

.ticker-track {
  display: flex;
  gap: 14px;
  width: max-content;
  align-items: center;
  padding: 4px 0;
}

.ticker-track:hover {
  animation-play-state: paused !important;
}

/* Row 1: Who Can Partner With Us (Scrolling LEFT) */
.ticker-track-left {
  animation: tickerScrollLeft 32s linear infinite;
}

/* Row 2: Services we offer (Scrolling RIGHT) */
.ticker-track-right {
  animation: tickerScrollRight 34s linear infinite;
}

@keyframes tickerScrollLeft {
  0% {
    transform: translateX(0);
  }
  100% {
    transform: translateX(-50%);
  }
}

@keyframes tickerScrollRight {
  0% {
    transform: translateX(-50%);
  }
  100% {
    transform: translateX(0);
  }
}

/* Themed Chips */
.ticker-chip-themed {
  display: inline-flex;
  align-items: center;
  padding: 9px 18px;
  border-radius: 999px;
  font-size: 0.88rem;
  font-weight: 600;
  white-space: nowrap;
  user-select: none;
  transition: transform 180ms ease, box-shadow 180ms ease;
  cursor: default;
}

.ticker-chip-themed:hover {
  transform: translateY(-2px);
}

/* Color Theme 1 (Row 1): Light Lavender Card Theme */
.chip-theme-lavender {
  background: linear-gradient(135deg, #FFFFFF 0%, #F5F1FD 100%) !important;
  border: 1px solid #D8CFF7 !important;
  color: #321E5C !important;
  box-shadow: 0 2px 8px rgba(110, 78, 209, 0.08) !important;
}

.chip-theme-lavender:hover {
  background: #EEE7FC !important;
  border-color: #8A6FE0 !important;
  box-shadow: 0 4px 12px rgba(110, 78, 209, 0.16) !important;
}

/* Color Theme 2 (Row 2): Rich Violet Lavender Theme */
.chip-theme-violet {
  background: linear-gradient(135deg, #EDE5FC 0%, #E2D5FA 100%) !important;
  border: 1px solid #C4B0F3 !important;
  color: #261350 !important;
  box-shadow: 0 2px 8px rgba(110, 78, 209, 0.12) !important;
}

.chip-theme-violet:hover {
  background: #DDD0F7 !important;
  border-color: #724CD8 !important;
  box-shadow: 0 4px 12px rgba(110, 78, 209, 0.20) !important;
}

/* Roles Section Layout Polish */
.roles-tabbed-layout {
  display: grid;
  grid-template-columns: 320px 1fr;
  gap: 28px;
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 32px;
  box-shadow: 0 6px 24px rgba(60, 40, 110, 0.05);
}

@media (max-width: 900px) {
  .roles-tabbed-layout {
    grid-template-columns: 1fr;
  }
}

.roles-tabs-nav {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.role-tab-btn {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-radius: 14px;
  border: 1px solid var(--border);
  background: #FAF8FE;
  text-align: left;
  cursor: pointer;
  transition: all 200ms ease;
  width: 100%;
}

.role-tab-btn:hover {
  background: #F0EAFF;
  border-color: var(--brand-300);
}

.role-tab-btn.active {
  background: var(--brand-600);
  border-color: var(--brand-600);
  color: #FFFFFF;
}

.role-tab-btn.active .role-tab-title,
.role-tab-btn.active span {
  color: #FFFFFF !important;
}

.role-tab-btn.active .role-tab-tag {
  background: rgba(255, 255, 255, 0.2) !important;
  color: #FFFFFF !important;
}

.role-tab-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--text-strong);
}

.role-tab-tag {
  display: inline-block;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--brand-700);
  background: var(--brand-100);
  padding: 2px 8px;
  border-radius: 6px;
  margin-top: 4px;
}

.role-detail-panel {
  padding: 12px 16px;
}

.role-hierarchy-diagram {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  padding: 14px 18px;
  background: #F7F5FC;
  border-radius: 10px;
  margin-top: 20px;
}

.hierarchy-node {
  font-size: 0.82rem;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 6px;
  background: #FFFFFF;
  border: 1px solid var(--border);
  color: var(--text-body);
}

.hierarchy-node.is-active {
  background: var(--brand-600);
  color: #FFFFFF;
  border-color: var(--brand-600);
}

.hierarchy-arrow {
  color: var(--brand-400);
  font-weight: 700;
}
"""

with open('css/style.css', 'a', encoding='utf-8') as f:
    f.write(ticker_css)
print("Updated css/style.css")

