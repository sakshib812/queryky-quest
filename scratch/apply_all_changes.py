import os
import re

# ==============================================================================
# 1. READ views/home.html
# ==============================================================================
with open('views/home.html', 'r', encoding='utf-8') as f:
    home_html = f.read()

# Extract the existing form body from the hero section to keep ALL fields intact
# Find <div id="hero-contact-card" ...> to </div>\n      </div>\n    </div>\n  </div>\n</section>
form_start_marker = '<div\n          id="hero-contact-card"'
if form_start_marker not in home_html:
    form_start_marker = 'id="hero-contact-card"'

form_start_idx = home_html.find(form_start_marker)
# Find the start of the div enclosing it
div_start_idx = home_html.rfind('<div', 0, form_start_idx)

# Find the end of the hero section
hero_end_marker = '</section>'
hero_end_idx = home_html.find(hero_end_marker)

hero_col_start_marker = '<!-- Right Column: Unified Partner & Customer Enquiry Form -->'
hero_col_start_idx = home_html.find(hero_col_start_marker)

# Extract the full inner content of hero-contact-card
card_end_idx = home_html.find('</div>\n      </div>\n    </div>\n  </div>', form_start_idx)
if card_end_idx == -1:
    card_end_idx = home_html.find('</div>\n      </div>\n    </div>\n</section>', form_start_idx)

# Let's inspect the exact form structure
form_html_full = home_html[div_start_idx:card_end_idx + 6] # including closing div

# Clean up any hero-specific badge from the form header if present
form_html_clean = re.sub(r'<span class="hero-card-badge">DIRECT ENQUIRY</span>\s*', '', form_html_full)

print("Found form length:", len(form_html_clean))

# Prepare HeroVisual HTML & SVG
hero_visual_markup = '''      <!-- Right Column: HeroVisual Hand-Crafted Illustration -->
      <div class="hero-visual-col" ng-controller="HeroVisualController">
        <div class="hero-visual-wrap" ng-class="{'hv-hovered': isHovered}" role="img" aria-label="One platform for recharge, bill payments, travel and gift cards">
          <span class="sr-only">Mobile recharge, bill payments, travel packages and gift cards in one place.</span>
          <svg class="hero-visual-svg" viewBox="0 0 520 520" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <!-- Subtle Screen Vertical Gradient -->
              <linearGradient id="hv-screen-grad" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#FFFFFF" />
                <stop offset="100%" stop-color="#F4F0FD" />
              </linearGradient>
              <!-- Soft Shadow for Satellite Tiles -->
              <filter id="hv-tile-shadow" x="-25%" y="-25%" width="150%" height="150%">
                <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#2B1B54" flood-opacity="0.10" />
              </filter>
              <!-- Soft Phone Ground Shadow -->
              <radialGradient id="hv-ground-shadow" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="#2B1B54" stop-opacity="0.16" />
                <stop offset="100%" stop-color="#2B1B54" stop-opacity="0" />
              </radialGradient>
            </defs>

            <!-- Faint Orbit Path (radius 205 at center 260, 260) -->
            <g class="hv-orbit-group">
              <circle class="hv-orbit-path" cx="260" cy="260" r="205" fill="none" stroke="#D1C4E9" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.6" />

              <!-- Connectors: Thin Dotted Lines -->
              <g class="hv-connectors" stroke="#C4B5FD" stroke-width="1.2" stroke-dasharray="3 4">
                <line class="hv-conn-line" x1="195" y1="175" x2="115" y2="115" />
                <line class="hv-conn-line" x1="325" y1="175" x2="405" y2="115" />
                <line class="hv-conn-line" x1="195" y1="345" x2="115" y2="405" />
                <line class="hv-conn-line" x1="325" y1="345" x2="405" y2="405" />
              </g>

              <!-- Traveling Dots Along Connectors -->
              <circle class="hv-travel-dot hv-dot-tl" r="3" fill="#6D4FC9" />
              <circle class="hv-travel-dot hv-dot-tr" r="3" fill="#6D4FC9" />
              <circle class="hv-travel-dot hv-dot-bl" r="3" fill="#F2B84B" />
              <circle class="hv-travel-dot hv-dot-br" r="3" fill="#F2B84B" />

              <!-- Paper Plane Flight Arc & Orbiting Plane -->
              <path class="hv-flight-arc" d="M 115 115 Q 260 25 405 115" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-dasharray="4 5" opacity="0.45" />
              <g class="hv-orbit-plane">
                <path d="M 0 -6 L 12 0 L 0 6 L 3 0 Z" fill="#5336A8" />
                <polygon points="0,-6 5,0 0,0" fill="#6D4FC9" />
              </g>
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

              <!-- Slide 0: Recharge -->
              <g class="hv-screen-slide" ng-class="{'is-active': activeService === 'recharge'}" data-service="recharge">
                <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
                <!-- Phone Outline & Signal Arcs & Amber Lightning Bolt -->
                <rect x="250" y="207" width="20" height="34" rx="4" fill="none" stroke="#5336A8" stroke-width="1.5" />
                <line x1="257" y1="235" x2="263" y2="235" stroke="#5336A8" stroke-width="1.5" />
                <path d="M 244 216 A 5 5 0 0 1 244 226" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
                <path d="M 276 216 A 5 5 0 0 0 276 226" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
                <polygon points="261,213 255,225 260,225 259,233 266,222 261,222" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
                <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Recharge</text>
                <!-- Progress Bar & Check Badge -->
                <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
                <rect class="hv-progress-fill" x="215" y="305" width="0" height="4" rx="2" fill="#5336A8" />
                <g class="hv-check-badge" transform="translate(315, 307)">
                  <circle cx="0" cy="0" r="6" fill="#5336A8" />
                  <path d="M -2.5 0 L -0.5 2 L 3 -2" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />
                </g>
              </g>

              <!-- Slide 1: Bill payment -->
              <g class="hv-screen-slide" ng-class="{'is-active': activeService === 'bills'}" data-service="bills">
                <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
                <!-- Mini receipt with zigzag bottom -->
                <path d="M 248 209 L 272 209 L 272 233 L 269 230 L 266 233 L 263 230 L 260 233 L 257 230 L 254 233 L 251 230 L 248 233 Z" fill="#FFFFFF" stroke="#5336A8" stroke-width="1.5" />
                <line x1="252" y1="215" x2="268" y2="215" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                <line x1="252" y1="220" x2="264" y2="220" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                <line x1="252" y1="225" x2="260" y2="225" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                <circle cx="269" cy="229" r="7" fill="#F2B84B" stroke="#D99B26" stroke-width="1.2" />
                <text x="269" y="232" text-anchor="middle" font-size="8" font-weight="700" fill="#2B1B54">₹</text>
                <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Bill payment</text>
                <!-- Progress Bar & Check Badge -->
                <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
                <rect class="hv-progress-fill" x="215" y="305" width="0" height="4" rx="2" fill="#5336A8" />
                <g class="hv-check-badge" transform="translate(315, 307)">
                  <circle cx="0" cy="0" r="6" fill="#5336A8" />
                  <path d="M -2.5 0 L -0.5 2 L 3 -2" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />
                </g>
              </g>

              <!-- Slide 2: Trip -->
              <g class="hv-screen-slide" ng-class="{'is-active': activeService === 'travel'}" data-service="travel">
                <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
                <path d="M 248 235 Q 255 220 262 232" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-dasharray="2 3" />
                <path d="M 264 227 C 264 223 269 223 269 227 C 269 231 266.5 234 266.5 234 C 266.5 234 264 231 264 227 Z" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
                <polygon points="248,211 270,220 256,224" fill="#5336A8" />
                <polygon points="248,211 256,224 252,223" fill="#6D4FC9" />
                <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Trip</text>
                <!-- Progress Bar & Check Badge -->
                <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
                <rect class="hv-progress-fill" x="215" y="305" width="0" height="4" rx="2" fill="#5336A8" />
                <g class="hv-check-badge" transform="translate(315, 307)">
                  <circle cx="0" cy="0" r="6" fill="#5336A8" />
                  <path d="M -2.5 0 L -0.5 2 L 3 -2" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />
                </g>
              </g>

              <!-- Slide 3: Gift card -->
              <g class="hv-screen-slide" ng-class="{'is-active': activeService === 'gift'}" data-service="gift">
                <circle cx="260" cy="225" r="36" fill="#EDE7F9" stroke="#5336A8" stroke-width="1.5" />
                <g transform="translate(260, 222) rotate(8)">
                  <rect x="-16" y="-11" width="32" height="22" rx="3.5" fill="#FFFFFF" stroke="#5336A8" stroke-width="1.5" />
                  <line x1="-16" y1="0" x2="16" y2="0" stroke="#5336A8" stroke-width="1.5" />
                  <line x1="0" y1="-11" x2="0" y2="11" stroke="#5336A8" stroke-width="1.5" />
                  <path d="M -4 -13 Q 0 -10 0 -11 Q 0 -10 4 -13" fill="none" stroke="#6D4FC9" stroke-width="1.4" stroke-linecap="round" />
                </g>
                <path d="M 276 211 Q 278 211 278 209 Q 278 211 280 211 Q 278 211 278 213 Q 278 211 276 211 Z" fill="#F2B84B" />
                <path d="M 244 231 Q 246 231 246 229 Q 246 231 248 231 Q 246 231 246 233 Q 246 231 244 231 Z" fill="#F2B84B" />
                <text class="hv-screen-title" x="260" y="285" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="13" font-weight="600" fill="#1D1533">Gift card</text>
                <!-- Progress Bar & Check Badge -->
                <rect class="hv-progress-bg" x="215" y="305" width="90" height="4" rx="2" fill="#E2D9F3" />
                <rect class="hv-progress-fill" x="215" y="305" width="0" height="4" rx="2" fill="#5336A8" />
                <g class="hv-check-badge" transform="translate(315, 307)">
                  <circle cx="0" cy="0" r="6" fill="#5336A8" />
                  <path d="M -2.5 0 L -0.5 2 L 3 -2" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />
                </g>
              </g>
            </g>

            <!-- ==================== SATELLITE TILES ==================== -->
            <g class="hv-tiles-group">
              <!-- Tile 1: Top-Left "Travel" -> /travel -->
              <a href="#/travel" class="hv-tile-link" aria-label="Travel: view travel services" ng-mouseenter="onTileHover('travel')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('travel')" ng-blur="onTileLeave()">
                <g class="hv-satellite-tile hv-tile-travel" transform="translate(67, 67)">
                  <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
                  <path d="M 26 50 Q 38 34 50 46" fill="none" stroke="#C4B5FD" stroke-width="1.4" stroke-dasharray="2 3" />
                  <path d="M 52 42 C 52 38 57 38 57 42 C 57 46 54.5 49 54.5 49 C 54.5 49 52 46 52 42 Z" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
                  <polygon points="26,30 52,39 36,44" fill="#5336A8" />
                  <polygon points="26,30 36,44 32,43" fill="#6D4FC9" />
                  <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Travel</text>
                </g>
              </a>

              <!-- Tile 2: Top-Right "Gift Cards" -> /gift-cards -->
              <a href="#/gift-cards" class="hv-tile-link" aria-label="Gift Cards: view gift card services" ng-mouseenter="onTileHover('gift')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('gift')" ng-blur="onTileLeave()">
                <g class="hv-satellite-tile hv-tile-gift" transform="translate(357, 67)">
                  <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
                  <g transform="translate(48, 42) rotate(8)">
                    <rect x="-18" y="-12" width="36" height="24" rx="4" fill="#F8F6FF" stroke="#5336A8" stroke-width="1.5" />
                    <line x1="-18" y1="0" x2="18" y2="0" stroke="#5336A8" stroke-width="1.5" />
                    <line x1="0" y1="-12" x2="0" y2="12" stroke="#5336A8" stroke-width="1.5" />
                    <path d="M -5 -15 Q 0 -11 0 -12 Q 0 -11 5 -15" fill="none" stroke="#6D4FC9" stroke-width="1.5" stroke-linecap="round" />
                  </g>
                  <path class="hv-sparkle" d="M 68 28 Q 70 28 70 26 Q 70 28 72 28 Q 70 28 70 30 Q 70 28 68 28 Z" fill="#F2B84B" />
                  <path class="hv-sparkle" d="M 26 52 Q 28 52 28 50 Q 28 52 30 52 Q 28 52 28 54 Q 28 52 26 52 Z" fill="#F2B84B" />
                  <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Gift Cards</text>
                </g>
              </a>

              <!-- Tile 3: Bottom-Left "Recharge" -> #services -->
              <a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Recharge: view recharge services" ng-mouseenter="onTileHover('recharge')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('recharge')" ng-blur="onTileLeave()">
                <g class="hv-satellite-tile hv-tile-recharge" transform="translate(67, 357)">
                  <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
                  <rect x="38" y="27" width="20" height="30" rx="3.5" fill="none" stroke="#5336A8" stroke-width="1.5" />
                  <line x1="45" y1="52" x2="51" y2="52" stroke="#5336A8" stroke-width="1.5" />
                  <path class="hv-signal-arc" d="M 32 30 A 6 6 0 0 1 32 38" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
                  <path class="hv-signal-arc" d="M 64 30 A 6 6 0 0 0 64 38" fill="none" stroke="#B8A5E8" stroke-width="1.4" stroke-linecap="round" />
                  <polygon class="hv-bolt-anim" points="48,34 42,45 48,45 46,52 54,41 48,41" fill="#F2B84B" stroke="#D99B26" stroke-width="0.8" />
                  <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Recharge</text>
                </g>
              </a>

              <!-- Tile 4: Bottom-Right "Bill Payments" -> #services -->
              <a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Bill Payments: view bill payment services" ng-mouseenter="onTileHover('bills')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('bills')" ng-blur="onTileLeave()">
                <g class="hv-satellite-tile hv-tile-bills" transform="translate(357, 357)">
                  <rect x="0" y="0" width="96" height="96" rx="22" ry="22" fill="#FFFFFF" stroke="#E5DEF5" stroke-width="1" filter="url(#hv-tile-shadow)" />
                  <path d="M 35 26 L 57 26 L 57 52 L 54 49 L 51 52 L 48 49 L 45 52 L 42 49 L 39 52 L 36 49 L 33 52 L 35 52 Z" fill="#F8F6FF" stroke="#5336A8" stroke-width="1.5" />
                  <line x1="39" y1="32" x2="53" y2="32" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                  <line x1="39" y1="37" x2="49" y2="37" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                  <line x1="39" y1="42" x2="45" y2="42" stroke="#B8A5E8" stroke-width="1.5" stroke-linecap="round" />
                  <g class="hv-coin-anim" transform="translate(56, 44)">
                    <circle cx="0" cy="0" r="8" fill="#F2B84B" stroke="#D99B26" stroke-width="1.2" />
                    <text x="0" y="3" text-anchor="middle" font-size="9" font-weight="800" fill="#2B1B54">₹</text>
                  </g>
                  <text x="48" y="78" text-anchor="middle" font-family="var(--font-heading, sans-serif)" font-size="12" font-weight="600" fill="#1D1533">Bill Payments</text>
                </g>
              </a>
            </g>
          </svg>
        </div>
      </div>'''

# 2. Update the Hero in home_html
# Remove the trust row from hero-content
trust_row_marker = '<!-- Feature Highlights Row -->'
trust_row_idx = home_html.find(trust_row_marker)
if trust_row_idx != -1:
    trust_row_end = home_html.find('</div>\n      </div>', trust_row_idx)
    # The end of trust row is after its closing tag
    # Let's find </div closing the hero-trust-row
    sub_slice = home_html[trust_row_idx:hero_col_start_idx]
    # Replace sub_slice with empty string
    home_html = home_html[:trust_row_idx] + home_html[trust_row_idx + len(sub_slice):]

# Now find where hero_col_start_marker is located after removing trust row
hero_col_start_idx = home_html.find(hero_col_start_marker)
hero_section_end_idx = home_html.find('</section>', hero_col_start_idx)

# Find the end of hero-grid before </section>
grid_end_idx = home_html.rfind('</div>\n  </div>', 0, hero_section_end_idx)

# Replace the hero form column with hero_visual_markup
home_html = home_html[:hero_col_start_idx] + hero_visual_markup + '\n    ' + home_html[grid_end_idx:]

# 3. Build Bottom Contact Section
bottom_contact_section = f'''<!-- ==========================================================================
     13. CONTACT SECTION (Unified Partner & Customer Enquiry)
     ========================================================================== -->
<section id="contact" class="home-contact-section" aria-labelledby="contact-heading">
  <div class="container">
    <div class="home-contact-grid">
      <!-- Left Column: Eyebrow, Heading, Subtitle, Contact Details -->
      <div class="home-contact-info-col">
        <div class="contact-eyebrow">
          <span class="contact-eyebrow-line" aria-hidden="true"></span>
          <span>CONTACT</span>
        </div>
        <h2 id="contact-heading" class="home-contact-title">Ready to grow with Lavira?</h2>
        <p class="home-contact-subtitle">Share a few details and our team will get back to you soon.</p>

        <div class="contact-details-list">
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
        </div>
      </div>

      <!-- Right Column: Enquiry Form Card -->
      <div class="home-contact-form-col">
        {form_html_clean}
      </div>
    </div>
  </div>
</section>
'''

# Replace final-cta-band with bottom_contact_section
cta_band_marker = '<!-- ==========================================================================\n     13. CLOSING CALLOUT BANNER'
if cta_band_marker in home_html:
    cta_start = home_html.find(cta_band_marker)
    home_html = home_html[:cta_start] + bottom_contact_section
else:
    # Look for class="final-cta-band"
    cta_start = home_html.find('class="final-cta-band"')
    sec_start = home_html.rfind('<section', 0, cta_start)
    home_html = home_html[:sec_start] + bottom_contact_section

# Also update the FAQ section Talk to us button to scroll to contact instead of hero
home_html = home_html.replace('ng-click="scrollToAnchor(\'hero\', $event)" href="#hero" class="btn btn-primary btn-block">Talk to our team',
                              'ng-click="scrollToAnchor(\'contact\', $event)" href="#contact" class="btn btn-primary btn-block">Talk to our team')

# Write updated views/home.html
with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(home_html)

print("Updated views/home.html successfully!")

