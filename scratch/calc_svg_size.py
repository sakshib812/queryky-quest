# Let's design the HeroVisual SVG and calculate its size
svg_content = '''<div class="hero-visual-wrap" role="img" aria-label="One platform for recharge, bill payments, travel and gift cards">
  <span class="sr-only">Mobile recharge, bill payments, travel packages and gift cards in one place.</span>
  <svg class="hero-visual-svg" viewBox="0 0 520 520" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <!-- Subtle Screen Vertical Gradient -->
      <linearGradient id="hv-screen-grad" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#FFFFFF" />
        <stop offset="100%" stop-color="#F2EEFC" />
      </linearGradient>
      <!-- Soft Shadow for Satellite Tiles -->
      <filter id="hv-tile-shadow" x="-20%" y="-20%" width="140%" height="140%">
        <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#2B1B54" flood-opacity="0.10" />
      </filter>
      <!-- Soft Phone Ground Shadow -->
      <radialGradient id="hv-ground-shadow" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="#2B1B54" stop-opacity="0.18" />
        <stop offset="100%" stop-color="#2B1B54" stop-opacity="0" />
      </radialGradient>
    </defs>

    <!-- Faint Orbit Path (dashed circle, radius 205 at center 260, 260) -->
    <circle class="hv-orbit-path" cx="260" cy="260" r="205" fill="none" stroke="#D1C4E9" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.6" />

    <!-- Dotted Connectors from Phone to Tiles -->
    <g class="hv-connectors" stroke="#C4B5FD" stroke-width="1.5" stroke-dasharray="3 4">
      <!-- Line to Top-Left (Travel: 110, 110 to Phone: 195, 175) -->
      <line class="hv-conn-line hv-conn-tl" x1="195" y1="175" x2="110" y2="110" />
      <!-- Line to Top-Right (Gift Cards: 410, 110 to Phone: 325, 175) -->
      <line class="hv-conn-line hv-conn-tr" x1="325" y1="175" x2="410" y2="110" />
      <!-- Line to Bottom-Left (Recharge: 110, 410 to Phone: 195, 345) -->
      <line class="hv-conn-line hv-conn-bl" x1="195" y1="345" x2="110" y2="410" />
      <!-- Line to Bottom-Right (Bills: 410, 410 to Phone: 325, 345) -->
      <line class="hv-conn-line hv-conn-br" x1="325" y1="345" x2="410" y2="410" />
    </g>

    <!-- Traveling Dots Along Connectors -->
    <circle class="hv-travel-dot hv-dot-tl" r="3" fill="#6D4FC9" />
    <circle class="hv-travel-dot hv-dot-tr" r="3" fill="#6D4FC9" />
    <circle class="hv-travel-dot hv-dot-bl" r="3" fill="#F2B84B" />
    <circle class="hv-travel-dot hv-dot-br" r="3" fill="#F2B84B" />

    <!-- Extra Life: Paper Plane Flight Arc across the top -->
    <path class="hv-flight-arc" d="M 110 110 Q 260 20 410 110" fill="none" stroke="#B8A5E8" stroke-width="1.5" stroke-dasharray="4 5" opacity="0.45" />
    <g class="hv-orbit-plane">
      <path d="M 0 -7 L 14 0 L 0 7 L 3 0 Z" fill="#6D4FC9" />
      <polygon points="0,-7 6,0 0,0" fill="#5336A8" />
    </g>

    <!-- Phone Ground Shadow -->
    <ellipse class="hv-phone-shadow" cx="260" cy="445" rx="72" ry="10" fill="url(#hv-ground-shadow)" />

    <!-- ==================== PHONE (Center) ==================== -->
    <g class="hv-phone-group">
      <!-- Phone Bezel (170 x 330, rx 36, ry 36) -->
      <rect class="hv-phone-bezel" x="175" y="95" width="170" height="330" rx="36" ry="36" fill="#1D1533" stroke="#2B1B54" stroke-width="1.5" />
      
      <!-- Phone Screen (154 x 314, rx 28, ry 28) -->
      <rect class="hv-phone-screen" x="183" y="103" width="154" height="314" rx="28" ry="28" fill="url(#hv-screen-grad)" />

      <!-- Speaker Notch -->
      <rect class="hv-phone-notch" x="238" y="112" width="44" height="4.5" rx="2.25" fill="#1D1533" opacity="0.6" />

      <!-- Screen Content Display Area (Cycles 4 services) -->
      <!-- Slide 1: Recharge -->
      <g class="hv-screen-slide hv-slide-recharge" data-service="recharge">
        <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
        <!-- Phone Outline & Signal Arcs & Amber Lightning Bolt -->
        <rect x="250" y="207" width="20" height="34" rx="4" fill="none" stroke="#5336A8" stroke-width="1.5" />
        <line x1="257" y1="235" x2="263" y2="235" stroke="#5336A8" stroke-width="1.5" />
        <polygon points="261,213 255,225 260,225 259,233 266,222 261,222" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
        <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Recharge</text>
        <!-- Progress Bar & Check Badge -->
        <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
        <rect class="hv-progress-fill hv-fill-recharge" x="215" y="305" width="90" height="4" rx="2" fill="#6D4FC9" />
        <g class="hv-check-badge hv-check-recharge">
          <circle cx="260" cy="335" r="10" fill="#6D4FC9" />
          <path d="M 256 335 L 259 338 L 265 332" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
        </g>
      </g>

      <!-- Slide 2: Bill payment -->
      <g class="hv-screen-slide hv-slide-bill" data-service="bill">
        <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
        <!-- Wallet & Amber Coin with ₹ -->
        <rect x="244" y="213" width="32" height="24" rx="4" fill="#FFFFFF" stroke="#5336A8" stroke-width="1.5" />
        <path d="M 244 220 L 276 220" stroke="#5336A8" stroke-width="1.5" />
        <circle cx="264" cy="225" r="8" fill="#F2B84B" stroke="#D99B26" stroke-width="1" />
        <text x="264" y="228" text-anchor="middle" font-size="9" font-weight="700" fill="#2B1B54">₹</text>
        <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Bill payment</text>
        <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
        <rect class="hv-progress-fill hv-fill-bill" x="215" y="305" width="90" height="4" rx="2" fill="#6D4FC9" />
        <g class="hv-check-badge hv-check-bill">
          <circle cx="260" cy="335" r="10" fill="#6D4FC9" />
          <path d="M 256 335 L 259 338 L 265 332" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
        </g>
      </g>

      <!-- Slide 3: Trip -->
      <g class="hv-screen-slide hv-slide-trip" data-service="trip">
        <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
        <!-- Travel / Luggage & Compass Pin -->
        <path d="M 252 210 Q 260 205 268 210 L 268 238 L 252 238 Z" fill="none" stroke="#5336A8" stroke-width="1.5" />
        <path d="M 250 216 L 270 216" stroke="#5336A8" stroke-width="1.5" />
        <path d="M 260 212 L 260 236" stroke="#5336A8" stroke-width="1" stroke-dasharray="2 2" />
        <circle cx="260" cy="225" r="4" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
        <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Trip</text>
        <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
        <rect class="hv-progress-fill hv-fill-trip" x="215" y="305" width="90" height="4" rx="2" fill="#6D4FC9" />
        <g class="hv-check-badge hv-check-trip">
          <circle cx="260" cy="335" r="10" fill="#6D4FC9" />
          <path d="M 256 335 L 259 338 L 265 332" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
        </g>
      </g>

      <!-- Slide 4: Gift card -->
      <g class="hv-screen-slide hv-slide-gift" data-service="gift">
        <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
        <!-- Gift Card & Ribbon Knot -->
        <rect x="244" y="214" width="32" height="22" rx="4" fill="#FFFFFF" stroke="#5336A8" stroke-width="1.5" />
        <line x1="244" y1="225" x2="276" y2="225" stroke="#5336A8" stroke-width="1.5" />
        <line x1="260" y1="214" x2="260" y2="236" stroke="#5336A8" stroke-width="1.5" />
        <circle cx="260" cy="225" r="3" fill="#F2B84B" />
        <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Gift card</text>
        <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
        <rect class="hv-progress-fill hv-fill-gift" x="215" y="305" width="90" height="4" rx="2" fill="#6D4FC9" />
        <g class="hv-check-badge hv-check-gift">
          <circle cx="260" cy="335" r="10" fill="#6D4FC9" />
          <path d="M 256 335 L 259 338 L 265 332" fill="none" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
        </g>
      </g>
    </g>

    <!-- ==================== 4 SATELLITE TILES (Links) ==================== -->
    <!-- Tile 1: Top-Left "Travel" -> /travel -->
    <a href="#/travel" class="hv-tile-link" aria-label="Travel: view travel services">
      <g class="hv-satellite-tile hv-tile-travel" transform="translate(62, 62)">
        <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
        <!-- Hand-drawn Paper Plane over Dotted Path with Map Pin -->
        <g class="hv-tile-icon-wrap" transform="translate(48, 42)">
          <path d="M -22 12 Q -8 -6 8 4" fill="none" stroke="#B8A5E8" stroke-width="1.5" stroke-dasharray="2 3" />
          <!-- Small Map Pin -->
          <circle cx="-18" cy="12" r="3" fill="#6D4FC9" />
          <!-- Paper Plane -->
          <g class="hv-plane-anim" transform="translate(8, 4) rotate(15)">
            <polygon points="-12,-8 10,0 -12,8 -6,0" fill="#5336A8" />
            <polygon points="-12,-8 2,0 -6,0" fill="#6D4FC9" />
          </g>
        </g>
        <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Travel</text>
      </g>
    </a>

    <!-- Tile 2: Top-Right "Gift Cards" -> /gift-cards -->
    <a href="#/gift-cards" class="hv-tile-link" aria-label="Gift Cards: view gift card services">
      <g class="hv-satellite-tile hv-tile-gift" transform="translate(362, 62)">
        <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
        <!-- Tilted (8deg) Gift Card with Ribbon & Sparkles -->
        <g class="hv-tile-icon-wrap" transform="translate(48, 42)">
          <g class="hv-gift-tilt" transform="rotate(8)">
            <rect x="-18" y="-12" width="36" height="24" rx="4" fill="#F8F6FF" stroke="#5336A8" stroke-width="1.5" />
            <!-- Ribbon cross -->
            <line x1="-18" y1="0" x2="18" y2="0" stroke="#5336A8" stroke-width="1.5" />
            <line x1="0" y1="-12" x2="0" y2="12" stroke="#5336A8" stroke-width="1.5" />
            <!-- Small Bow -->
            <path d="M -5 -15 Q 0 -11 0 -12 Q 0 -11 5 -15" fill="none" stroke="#6D4FC9" stroke-width="1.5" stroke-linecap="round" />
          </g>
          <!-- 2 Four-point Sparkles -->
          <path class="hv-sparkle hv-sp-1" d="M 18 -10 Q 20 -10 20 -12 Q 20 -10 22 -10 Q 20 -10 20 -8 Q 20 -10 18 -10 Z" fill="#F2B84B" />
          <path class="hv-sparkle hv-sp-2" d="M -18 12 Q -16 12 -16 10 Q -16 12 -14 12 Q -16 12 -16 14 Q -16 12 -18 12 Z" fill="#F2B84B" />
        </g>
        <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Gift Cards</text>
      </g>
    </a>

    <!-- Tile 3: Bottom-Left "Recharge" -> #services -->
    <a href="#services" class="hv-tile-link" ng-click="scrollToAnchor('services', $event)" aria-label="Recharge: view recharge services">
      <g class="hv-satellite-tile hv-tile-recharge" transform="translate(62, 362)">
        <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
        <!-- Phone Outline, Signal Arcs & Amber Lightning Bolt -->
        <g class="hv-tile-icon-wrap" transform="translate(48, 42)">
          <rect x="-10" y="-15" width="20" height="30" rx="3.5" fill="none" stroke="#5336A8" stroke-width="1.5" />
          <line x1="-3" y1="10" x2="3" y2="10" stroke="#5336A8" stroke-width="1.5" />
          <!-- Signal Arcs -->
          <path class="hv-signal-arc" d="M -16 -12 A 6 6 0 0 1 -16 -4" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
          <path class="hv-signal-arc" d="M 16 -12 A 6 6 0 0 0 16 -4" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
          <!-- Amber Lightning Bolt -->
          <polygon class="hv-bolt-anim" points="0,-8 -6,3 0,3 -2,10 6,-1 0,-1" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
        </g>
        <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Recharge</text>
      </g>
    </a>

    <!-- Tile 4: Bottom-Right "Bill Payments" -> #services -->
    <a href="#services" class="hv-tile-link" ng-click="scrollToAnchor('services', $event)" aria-label="Bill Payments: view bill payment services">
      <g class="hv-satellite-tile hv-tile-bills" transform="translate(362, 362)">
        <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
        <!-- Wallet with Amber Coin showing ₹ and Small Check -->
        <g class="hv-tile-icon-wrap" transform="translate(48, 42)">
          <rect x="-16" y="-8" width="32" height="24" rx="4" fill="#F8F6FF" stroke="#5336A8" stroke-width="1.5" />
          <path d="M -16 0 L 16 0" stroke="#5336A8" stroke-width="1.5" />
          <!-- Coin -->
          <g class="hv-coin-anim">
            <circle cx="6" cy="-6" r="9" fill="#F2B84B" stroke="#D99B26" stroke-width="1.2" />
            <text x="6" y="-3" text-anchor="middle" font-size="10" font-weight="800" fill="#2B1B54">₹</text>
          </g>
          <!-- Small Check Badge -->
          <circle cx="-6" cy="6" r="5" fill="#6D4FC9" />
          <path d="M -8 6 L -6.5 7.5 L -4 4.5" fill="none" stroke="#FFFFFF" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" />
        </g>
        <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Bill Payments</text>
      </g>
    </a>
  </svg>
</div>'''

print('SVG Length in bytes:', len(svg_content.encode('utf-8')))
'''

