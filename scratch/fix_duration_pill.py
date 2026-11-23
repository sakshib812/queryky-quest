with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

old_pill_rule = """.travel-card-duration {
  position: absolute;
  bottom: 12px;
  right: 14px;
  padding: 4px 10px;
  border-radius: 8px;
  font-size: 0.75rem;
  font-weight: 600;
  background: rgba(43, 27, 84, 0.85);
  color: var(--white);
}"""

new_plain_rule = """.travel-card-duration {
  position: static !important;
  bottom: auto !important;
  right: auto !important;
  padding: 0 !important;
  border-radius: 0 !important;
  font-size: 12px !important;
  font-weight: 400 !important;
  background: none !important;
  color: rgba(255, 255, 255, 0.85) !important;
  margin-top: 2px !important;
  display: block !important;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.4) !important;
}"""

css = css.replace(old_pill_rule, new_plain_rule)

# Also ensure in our new section at bottom:
old_bottom_rule = """.travel-card-duration {
  font-size: 12px;
  color: rgba(255, 255, 255, 0.88);
  margin: 0;
  display: block;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.35);
}"""

new_bottom_rule = """.travel-card-duration {
  position: static !important;
  bottom: auto !important;
  right: auto !important;
  padding: 0 !important;
  border-radius: 0 !important;
  font-size: 12px !important;
  font-weight: 400 !important;
  background: none !important;
  color: rgba(255, 255, 255, 0.85) !important;
  margin-top: 2px !important;
  display: block !important;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.4) !important;
}"""

css = css.replace(old_bottom_rule, new_bottom_rule)

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated .travel-card-duration in css/style.css")

# Update travel-card-placeholder in views/travel.html and views/home.html
for vpath in ['views/travel.html', 'views/home.html']:
    with open(vpath, 'r', encoding='utf-8') as vf:
        vcontent = vf.read()
    
    # Remove redundant title inside placeholder box
    old_ph = """          <div ng-if="!pkg.image" class="travel-card-placeholder">
            <svg class="travel-card-ph-icon" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
              <rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>
              <circle cx="9" cy="9" r="2"/>
              <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>
            </svg>
            <span class="travel-card-ph-title">{{pkg.title}}</span>
          </div>"""
    
    new_ph = """          <div ng-if="!pkg.image" class="travel-card-placeholder">
            <svg class="travel-card-ph-icon" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
              <rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>
              <circle cx="9" cy="9" r="2"/>
              <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>
            </svg>
          </div>"""
    
    vcontent = vcontent.replace(old_ph, new_ph)
    
    # Also handle home.html placeholder
    old_home_ph = """        <div ng-if="!pkg.image" class="travel-card-placeholder">
          <svg class="travel-card-ph-icon" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
            <rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>
            <circle cx="9" cy="9" r="2"/>
            <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>
          </svg>
          <span class="travel-card-ph-title">{{pkg.title}}</span>
        </div>"""

    new_home_ph = """        <div ng-if="!pkg.image" class="travel-card-placeholder">
          <svg class="travel-card-ph-icon" width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>
            <circle cx="9" cy="9" r="2"/>
            <path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>
          </svg>
        </div>"""

    vcontent = vcontent.replace(old_home_ph, new_home_ph)
    
    with open(vpath, 'w', encoding='utf-8') as vf:
        vf.write(vcontent)
    print(f"Updated {vpath}")

