import re

with open('views/home.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Close hero-content properly before hero-visual-col
# Currently:
# </div> (closing hero-actions)
# <!-- Right Column: HeroVisual Hand-Crafted Illustration -->
# We need:
# </div> (closing hero-actions)
# </div> <!-- closing hero-content -->
# <!-- Right Column: HeroVisual Hand-Crafted Illustration -->

old_actions_end = '''          <a ng-click="scrollToAnchor('roles', $event)" href="#roles" class="hero-tertiary-link">
            Become a Partner &rarr;
          </a>
        </div>'''

new_actions_end = '''          <a ng-click="scrollToAnchor('roles', $event)" href="#roles" class="hero-tertiary-link">
            Become a Partner &rarr;
          </a>
        </div>
      </div>'''

if old_actions_end in c:
    c = c.replace(old_actions_end, new_actions_end, 1)
    print("Fixed hero-content closing div!")
else:
    print("WARNING: old_actions_end not found")

# Also check closing of hero-grid before Section 2
# After hero-visual-col, we need:
#       </div> <!-- closing hero-visual-col -->
#     </div> <!-- closing hero-grid -->
#   </div> <!-- closing container -->
# </section> <!-- closing hero-section -->

# 2. Fix the 4 satellite tiles SVG structure so transform="translate(...)" is not overwritten by CSS translateY
# Tile 1: Travel
old_tile_travel = '''<a href="#/travel" class="hv-tile-link" aria-label="Travel: view travel services" ng-mouseenter="onTileHover('travel')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('travel')" ng-blur="onTileLeave()">
<g class="hv-satellite-tile hv-tile-travel" transform="translate(67, 67)">'''

new_tile_travel = '''<a href="#/travel" class="hv-tile-link" aria-label="Travel: view travel services" ng-mouseenter="onTileHover('travel')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('travel')" ng-blur="onTileLeave()">
<g transform="translate(67, 67)">
<g class="hv-satellite-tile hv-tile-travel">'''

# Tile 2: Gift Cards
old_tile_gift = '''<a href="#/gift-cards" class="hv-tile-link" aria-label="Gift Cards: view gift card services" ng-mouseenter="onTileHover('gift')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('gift')" ng-blur="onTileLeave()">
<g class="hv-satellite-tile hv-tile-gift" transform="translate(357, 67)">'''

new_tile_gift = '''<a href="#/gift-cards" class="hv-tile-link" aria-label="Gift Cards: view gift card services" ng-mouseenter="onTileHover('gift')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('gift')" ng-blur="onTileLeave()">
<g transform="translate(357, 67)">
<g class="hv-satellite-tile hv-tile-gift">'''

# Tile 3: Recharge
old_tile_recharge = '''<a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Recharge: view recharge services" ng-mouseenter="onTileHover('recharge')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('recharge')" ng-blur="onTileLeave()">
<g class="hv-satellite-tile hv-tile-recharge" transform="translate(67, 357)">'''

new_tile_recharge = '''<a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Recharge: view recharge services" ng-mouseenter="onTileHover('recharge')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('recharge')" ng-blur="onTileLeave()">
<g transform="translate(67, 357)">
<g class="hv-satellite-tile hv-tile-recharge">'''

# Tile 4: Bills
old_tile_bills = '''<a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Bill Payments: view bill payment services" ng-mouseenter="onTileHover('bills')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('bills')" ng-blur="onTileLeave()">
<g class="hv-satellite-tile hv-tile-bills" transform="translate(357, 357)">'''

new_tile_bills = '''<a href="#services" ng-click="scrollToAnchor('services', $event)" class="hv-tile-link" aria-label="Bill Payments: view bill payment services" ng-mouseenter="onTileHover('bills')" ng-mouseleave="onTileLeave()" ng-focus="onTileHover('bills')" ng-blur="onTileLeave()">
<g transform="translate(357, 357)">
<g class="hv-satellite-tile hv-tile-bills">'''

# For each tile, we added an opening <g>, so we need an extra </g> before </a>
c = c.replace(old_tile_travel, new_tile_travel)
c = c.replace(old_tile_gift, new_tile_gift)
c = c.replace(old_tile_recharge, new_tile_recharge)
c = c.replace(old_tile_bills, new_tile_bills)

# Close the extra <g> tags
# In the original, each tile ended with:
# <text x="48" y="78" ...>Label</text>\n</g>\n</a>
# Replace with </g>\n</g>\n</a>
c = re.sub(r'(<text x="48" y="78"[^>]*>[^<]*</text>\s*</g>)(\s*</a>)', r'\1\n</g>\2', c)

with open('views/home.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated views/home.html successfully!")

