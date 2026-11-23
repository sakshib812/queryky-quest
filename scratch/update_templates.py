import re

def update_home_view():
    with open('views/home.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove floating mini-cards from hero-content
    old_mini_cards = '''        <!-- Floating Mini Cards -->
        <div class="hero-mini-card hero-mini-card-1" aria-hidden="true">
          <span class="hero-mini-card-icon">&#10003;</span>
          <span>Recharge done</span>
        </div>
        <div class="hero-mini-card hero-mini-card-2" aria-hidden="true">
          <span class="hero-mini-card-icon">&#9992;</span>
          <span>Trip planned</span>
        </div>
        <div class="hero-mini-card hero-mini-card-3" aria-hidden="true">
          <span class="hero-mini-card-icon">&#127873;</span>
          <span>Gift card sent</span>
        </div>'''
    
    if old_mini_cards in content:
        content = content.replace(old_mini_cards, '')
    else:
        # Regex fallback
        content = re.sub(r'<!-- Floating Mini Cards -->\s*<div class="hero-mini-card hero-mini-card-1".*?<span>Gift card sent</span>\s*</div>\s*', '', content, flags=re.DOTALL)

    # 2. Insert mini-cards into hero-card-col with SVG gift icon and id="contact"
    target_hero_card_col = '<div class="hero-card-col fade-in-on-load fade-in-on-load-delay-1">'
    replacement_hero_card_col = '''<!-- Right Column: Unified Partner & Customer Enquiry Form -->
      <div id="contact" class="hero-card-col fade-in-on-load fade-in-on-load-delay-1" style="position: relative;">
        <!-- Floating Mini Cards (Decorative layer inside hero container, zero text/input overlap) -->
        <div class="hero-mini-card hero-mini-card-1" aria-hidden="true">
          <span class="hero-mini-card-icon">&#10003;</span>
          <span>Recharge done</span>
        </div>
        <div class="hero-mini-card hero-mini-card-2" aria-hidden="true">
          <span class="hero-mini-card-icon">&#9992;</span>
          <span>Trip planned</span>
        </div>
        <div class="hero-mini-card hero-mini-card-3" aria-hidden="true">
          <span class="hero-mini-card-icon" style="display: inline-flex; align-items: center; justify-content: center;">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="3" y="8" width="18" height="14" rx="2" />
              <path d="M12 8v14" />
              <path d="M19.5 8a2.5 2.5 0 0 0 0-5A4.5 4.5 0 0 0 12 7.5a4.5 4.5 0 0 0-7.5-4.5 2.5 2.5 0 0 0 0 5" />
            </svg>
          </span>
          <span>Gift card sent</span>
        </div>'''

    if target_hero_card_col in content:
        content = content.replace(target_hero_card_col, replacement_hero_card_col)

    # 3. Form input / floating label order and placeholder=" "
    # Row 1: firstName & lastName
    old_row1 = '''              <!-- Row 1: Name fields -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('firstName'), 'has-value': !!formData.firstName, 'has-error': touchedFields.firstName && fieldErrors.firstName}">
                  <label for="hero-firstname" class="form-floating-label">First Name *</label>
                  <input
                    type="text"
                    id="hero-firstname"
                    name="firstName"
                    ng-model="formData.firstName"
                    ng-focus="onFieldFocus('firstName')"
                    ng-blur="onFieldBlur('firstName')"
                    class="form-input"
                    required
                    autocomplete="given-name"
                  />
                  <span ng-if="touchedFields.firstName && fieldErrors.firstName" class="form-field-error-text">{{fieldErrors.firstName}}</span>
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('lastName'), 'has-value': !!formData.lastName, 'has-error': touchedFields.lastName && fieldErrors.lastName}">
                  <label for="hero-lastname" class="form-floating-label">Last Name *</label>
                  <input
                    type="text"
                    id="hero-lastname"
                    name="lastName"
                    ng-model="formData.lastName"
                    ng-focus="onFieldFocus('lastName')"
                    ng-blur="onFieldBlur('lastName')"
                    class="form-input"
                    required
                    autocomplete="family-name"
                  />
                  <span ng-if="touchedFields.lastName && fieldErrors.lastName" class="form-field-error-text">{{fieldErrors.lastName}}</span>
                </div>
              </div>'''

    new_row1 = '''              <!-- Row 1: Name fields -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('firstName'), 'has-value': !!formData.firstName, 'has-error': touchedFields.firstName && fieldErrors.firstName}">
                  <input
                    type="text"
                    id="hero-firstname"
                    name="firstName"
                    ng-model="formData.firstName"
                    ng-focus="onFieldFocus('firstName')"
                    ng-blur="onFieldBlur('firstName')"
                    class="form-input"
                    placeholder=" "
                    required
                    autocomplete="given-name"
                  />
                  <label for="hero-firstname" class="form-floating-label">First Name *</label>
                  <span ng-if="touchedFields.firstName && fieldErrors.firstName" class="form-field-error-text">{{fieldErrors.firstName}}</span>
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('lastName'), 'has-value': !!formData.lastName, 'has-error': touchedFields.lastName && fieldErrors.lastName}">
                  <input
                    type="text"
                    id="hero-lastname"
                    name="lastName"
                    ng-model="formData.lastName"
                    ng-focus="onFieldFocus('lastName')"
                    ng-blur="onFieldBlur('lastName')"
                    class="form-input"
                    placeholder=" "
                    required
                    autocomplete="family-name"
                  />
                  <label for="hero-lastname" class="form-floating-label">Last Name *</label>
                  <span ng-if="touchedFields.lastName && fieldErrors.lastName" class="form-field-error-text">{{fieldErrors.lastName}}</span>
                </div>
              </div>'''
    content = content.replace(old_row1, new_row1)

    # Row 2: Mobile & Email
    old_row2 = '''              <!-- Row 2: Mobile & Email -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('mobile'), 'has-value': !!formData.mobile, 'has-error': touchedFields.mobile && fieldErrors.mobile}">
                  <label for="hero-mobile" class="form-floating-label">Mobile Number *</label>
                  <div class="mobile-input-wrapper">
                    <span class="mobile-country-code">+91</span>
                    <input
                      type="tel"
                      id="hero-mobile"
                      name="mobile"
                      ng-model="formData.mobile"
                      ng-focus="onFieldFocus('mobile')"
                      ng-blur="onFieldBlur('mobile')"
                      class="form-input mobile-input"
                      placeholder="98765 43210"
                      maxlength="10"
                      required
                    />
                  </div>
                  <span ng-if="touchedFields.mobile && fieldErrors.mobile" class="form-field-error-text">{{fieldErrors.mobile}}</span>
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('email'), 'has-value': !!formData.email, 'has-error': touchedFields.email && fieldErrors.email}">
                  <label for="hero-email" class="form-floating-label">Email Address *</label>
                  <input
                    type="email"
                    id="hero-email"
                    name="email"
                    ng-model="formData.email"
                    ng-focus="onFieldFocus('email')"
                    ng-blur="onFieldBlur('email')"
                    class="form-input"
                    required
                    placeholder="name@business.com"
                  />
                  <span ng-if="touchedFields.email && fieldErrors.email" class="form-field-error-text">{{fieldErrors.email}}</span>
                </div>
              </div>'''

    new_row2 = '''              <!-- Row 2: Mobile & Email -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('mobile'), 'has-value': !!formData.mobile, 'has-error': touchedFields.mobile && fieldErrors.mobile}">
                  <div class="mobile-input-wrapper">
                    <span class="mobile-country-code">+91</span>
                    <input
                      type="tel"
                      id="hero-mobile"
                      name="mobile"
                      ng-model="formData.mobile"
                      ng-focus="onFieldFocus('mobile')"
                      ng-blur="onFieldBlur('mobile')"
                      class="form-input mobile-input"
                      placeholder=" "
                      maxlength="10"
                      required
                    />
                  </div>
                  <label for="hero-mobile" class="form-floating-label phone-floating-label">Mobile Number *</label>
                  <span ng-if="touchedFields.mobile && fieldErrors.mobile" class="form-field-error-text">{{fieldErrors.mobile}}</span>
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('email'), 'has-value': !!formData.email, 'has-error': touchedFields.email && fieldErrors.email}">
                  <input
                    type="email"
                    id="hero-email"
                    name="email"
                    ng-model="formData.email"
                    ng-focus="onFieldFocus('email')"
                    ng-blur="onFieldBlur('email')"
                    class="form-input"
                    placeholder=" "
                    required
                  />
                  <label for="hero-email" class="form-floating-label">Email Address *</label>
                  <span ng-if="touchedFields.email && fieldErrors.email" class="form-field-error-text">{{fieldErrors.email}}</span>
                </div>
              </div>'''
    content = content.replace(old_row2, new_row2)

    # Row 3: User type & Business name
    old_row3 = '''              <!-- Row 3: User Type & Business Name -->
              <div class="form-row-2">
                <div class="form-field-group has-value">
                  <label for="hero-usertype" class="form-floating-label">I am a *</label>
                  <select
                    id="hero-usertype"
                    name="userType"
                    ng-model="formData.userType"
                    class="form-input form-select"
                  >
                    <option ng-repeat="ut in userTypes" value="{{ut}}">{{ut}}</option>
                  </select>
                </div>

                <div class="form-field-group" ng-if="formData.userType !== 'Customer'" ng-class="{'has-focus': isFieldFocused('businessName'), 'has-value': !!formData.businessName}">
                  <label for="hero-business" class="form-floating-label">Business / Shop Name</label>
                  <input
                    type="text"
                    id="hero-business"
                    name="businessName"
                    ng-model="formData.businessName"
                    ng-focus="onFieldFocus('businessName')"
                    ng-blur="onFieldBlur('businessName')"
                    class="form-input"
                  />
                </div>
              </div>'''

    new_row3 = '''              <!-- Row 3: User Type & Business Name -->
              <div class="form-row-2">
                <div class="form-field-group is-select has-value">
                  <select
                    id="hero-usertype"
                    name="userType"
                    ng-model="formData.userType"
                    class="form-input form-select"
                  >
                    <option ng-repeat="ut in userTypes" value="{{ut}}">{{ut}}</option>
                  </select>
                  <label for="hero-usertype" class="form-floating-label">I am a *</label>
                </div>

                <div class="form-field-group" ng-if="formData.userType !== 'Customer'" ng-class="{'has-focus': isFieldFocused('businessName'), 'has-value': !!formData.businessName}">
                  <input
                    type="text"
                    id="hero-business"
                    name="businessName"
                    ng-model="formData.businessName"
                    ng-focus="onFieldFocus('businessName')"
                    ng-blur="onFieldBlur('businessName')"
                    class="form-input"
                    placeholder=" "
                  />
                  <label for="hero-business" class="form-floating-label">Business / Shop Name</label>
                </div>
              </div>'''
    content = content.replace(old_row3, new_row3)

    # Row 4: City & PIN
    old_row4 = '''              <!-- Row 4: City & PIN Code -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('city'), 'has-value': !!formData.city}">
                  <label for="hero-city" class="form-floating-label">City</label>
                  <input
                    type="text"
                    id="hero-city"
                    name="city"
                    ng-model="formData.city"
                    ng-focus="onFieldFocus('city')"
                    ng-blur="onFieldBlur('city')"
                    class="form-input"
                  />
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('pin'), 'has-value': !!formData.pin, 'has-error': touchedFields.pin && fieldErrors.pin}">
                  <label for="hero-pin" class="form-floating-label">PIN Code</label>
                  <input
                    type="text"
                    id="hero-pin"
                    name="pin"
                    ng-model="formData.pin"
                    ng-focus="onFieldFocus('pin')"
                    ng-blur="onFieldBlur('pin')"
                    class="form-input"
                    maxlength="6"
                  />
                  <span ng-if="touchedFields.pin && fieldErrors.pin" class="form-field-error-text">{{fieldErrors.pin}}</span>
                </div>
              </div>'''

    new_row4 = '''              <!-- Row 4: City & PIN Code -->
              <div class="form-row-2">
                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('city'), 'has-value': !!formData.city}">
                  <input
                    type="text"
                    id="hero-city"
                    name="city"
                    ng-model="formData.city"
                    ng-focus="onFieldFocus('city')"
                    ng-blur="onFieldBlur('city')"
                    class="form-input"
                    placeholder=" "
                  />
                  <label for="hero-city" class="form-floating-label">City</label>
                </div>

                <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('pin'), 'has-value': !!formData.pin, 'has-error': touchedFields.pin && fieldErrors.pin}">
                  <input
                    type="text"
                    id="hero-pin"
                    name="pin"
                    ng-model="formData.pin"
                    ng-focus="onFieldFocus('pin')"
                    ng-blur="onFieldBlur('pin')"
                    class="form-input"
                    placeholder=" "
                    maxlength="6"
                  />
                  <label for="hero-pin" class="form-floating-label">PIN Code</label>
                  <span ng-if="touchedFields.pin && fieldErrors.pin" class="form-field-error-text">{{fieldErrors.pin}}</span>
                </div>
              </div>'''
    content = content.replace(old_row4, new_row4)

    # Interested in
    old_interest = '''              <!-- Primary Interest Selector -->
              <div class="form-field-group has-value">
                <label for="hero-interested" class="form-floating-label">Interested in *</label>
                <select
                  id="hero-interested"
                  name="interestedIn"
                  ng-model="formData.interestedIn"
                  class="form-input form-select"
                >
                  <option ng-repeat="opt in interestOptions" value="{{opt}}">{{opt}}</option>
                </select>
              </div>'''

    new_interest = '''              <!-- Primary Interest Selector -->
              <div class="form-field-group is-select has-value">
                <select
                  id="hero-interested"
                  name="interestedIn"
                  ng-model="formData.interestedIn"
                  class="form-input form-select"
                >
                  <option ng-repeat="opt in interestOptions" value="{{opt}}">{{opt}}</option>
                </select>
                <label for="hero-interested" class="form-floating-label">Interested in *</label>
              </div>'''
    content = content.replace(old_interest, new_interest)

    # Message (Optional)
    old_msg = '''              <!-- Message (Optional) -->
              <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('message'), 'has-value': !!formData.message}">
                <label for="hero-message" class="form-floating-label">Your Message or Query (Optional)</label>
                <textarea
                  id="hero-message"
                  name="message"
                  ng-model="formData.message"
                  ng-focus="onFieldFocus('message')"
                  ng-blur="onFieldBlur('message')"
                  class="form-input form-textarea"
                  rows="2"
                  maxlength="500"
                ></textarea>
              </div>'''

    new_msg = '''              <!-- Message (Optional) -->
              <div class="form-field-group" ng-class="{'has-focus': isFieldFocused('message'), 'has-value': !!formData.message}">
                <textarea
                  id="hero-message"
                  name="message"
                  ng-model="formData.message"
                  ng-focus="onFieldFocus('message')"
                  ng-blur="onFieldBlur('message')"
                  class="form-input form-textarea"
                  rows="2"
                  placeholder=" "
                  maxlength="500"
                ></textarea>
                <label for="hero-message" class="form-floating-label">Your Message or Query (Optional)</label>
              </div>'''
    content = content.replace(old_msg, new_msg)

    # Checkbox
    old_checkbox = '''              <!-- Consent Checkbox -->
              <div class="form-checkbox-group" ng-class="{'has-error': touchedFields.consent && fieldErrors.consent}">
                <label class="form-checkbox-label">
                  <input
                    type="checkbox"
                    name="consent"
                    ng-model="formData.consent"
                    required
                    class="form-checkbox"
                  />
                  <span class="checkbox-custom" aria-hidden="true"></span>
                  <span class="checkbox-text">
                    I agree to be contacted by Lavira by phone, WhatsApp or email regarding my enquiry.
                  </span>
                </label>
                <span ng-if="touchedFields.consent && fieldErrors.consent" class="form-field-error-text">{{fieldErrors.consent}}</span>
              </div>'''

    new_checkbox = '''              <!-- Consent Checkbox -->
              <div class="form-checkbox-group" ng-class="{'has-error': touchedFields.consent && fieldErrors.consent}">
                <label class="custom-checkbox-wrapper">
                  <input
                    type="checkbox"
                    name="consent"
                    ng-model="formData.consent"
                    required
                    class="custom-checkbox-input"
                  />
                  <span class="custom-checkbox-box" aria-hidden="true">
                    <svg class="custom-checkbox-check" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                      <polyline points="20 6 9 17 4 12"></polyline>
                    </svg>
                  </span>
                  <span class="custom-checkbox-label">
                    I agree to be contacted by Lavira by phone, WhatsApp or email regarding my enquiry.
                  </span>
                </label>
                <span ng-if="touchedFields.consent && fieldErrors.consent" class="form-field-error-text">{{fieldErrors.consent}}</span>
              </div>'''
    content = content.replace(old_checkbox, new_checkbox)

    with open('views/home.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/home.html updated successfully!')

def update_travel_view():
    with open('views/travel.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update banner class
    old_banner = '''  <!-- Banner -->
  <div class="page-banner" style="background: linear-gradient(135deg, #F3EFFE 0%, #E4DBFC 100%); padding: 60px 0 40px; border-bottom: 1px solid var(--border);">'''
    new_banner = '''  <!-- Banner -->
  <div class="page-banner travel-page-banner">'''
    content = content.replace(old_banner, new_banner)

    # 2. Restructure controls bar to 2 neat rows
    old_controls = '''  <!-- Sticky Controls Bar -->
  <div class="travel-controls-bar" style="position: sticky; top: 76px; z-index: 90; background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(14px); border-bottom: 1px solid var(--border); padding: 16px 0; box-shadow: 0 4px 16px rgba(83, 54, 168, 0.05);">
    <div class="container">
      <div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center; justify-content: space-between;">
        <!-- Segmented Type Control -->
        <div class="segmented-control" style="display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 999px; padding: 4px;">
          <button type="button" ng-click="typeFilter = 'all'; syncUrl()" ng-style="typeFilter === 'all' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">All</button>
          <button type="button" ng-click="typeFilter = 'domestic'; syncUrl()" ng-style="typeFilter === 'domestic' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">Domestic</button>
          <button type="button" ng-click="typeFilter = 'international'; syncUrl()" ng-style="typeFilter === 'international' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">International</button>
        </div>

        <!-- Search Input -->
        <div style="flex: 1; min-width: 220px; max-width: 340px;">
          <input
            type="text"
            ng-model="searchQuery"
            ng-change="syncUrl()"
            placeholder="Search destination or package..."
            class="form-input"
            style="padding: 8px 16px; font-size: 0.9rem; border-radius: 999px;"
          />
        </div>

        <!-- Duration & Budget & Sort Selectors -->
        <div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center;">
          <select ng-model="durationFilter" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 12px; font-size: 0.85rem; border-radius: 10px; width: auto;">
            <option value="all">All Durations</option>
            <option value="up-to-3">Up to 3 nights</option>
            <option value="4-5">4 to 5 nights</option>
            <option value="6+">6+ nights</option>
          </select>

          <select ng-model="budgetFilter" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 12px; font-size: 0.85rem; border-radius: 10px; width: auto;">
            <option value="all">All Budgets</option>
            <option value="under-25k">Under ₹25,000</option>
            <option value="25k-50k">₹25,000 - ₹50,000</option>
            <option value="50k-100k">₹50,000 - ₹1,00,000</option>
            <option value="100k+">₹1,00,000+</option>
          </select>

          <select ng-model="sortBy" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 12px; font-size: 0.85rem; border-radius: 10px; width: auto;">
            <option value="popular">Most Popular</option>
            <option value="price-asc">Price: Low to High</option>
            <option value="price-desc">Price: High to Low</option>
            <option value="duration">Duration</option>
          </select>

          <button type="button" class="btn btn-secondary btn-sm" ng-click="clearFilters()" style="padding: 6px 14px; font-size: 0.8rem;">
            Clear
          </button>
        </div>
      </div>

      <!-- Theme Chips Row -->
      <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; align-items: center;">
        <span style="font-size: 0.8rem; font-weight: 700; color: var(--text-muted); text-transform: uppercase;">Themes:</span>
        <button
          type="button"
          ng-repeat="t in themes"
          ng-click="themeFilter = (themeFilter === t ? 'all' : t); syncUrl()"
          ng-style="themeFilter === t ? {'background':'var(--brand-600)','color':'#FFF','border-color':'var(--brand-600)'} : {'background':'var(--white)','color':'var(--text-body)','border-color':'var(--border)'}"
          style="padding: 4px 12px; border-radius: 999px; border: 1px solid var(--border); font-size: 0.78rem; font-weight: 600; cursor: pointer; transition: all 0.2s ease;"
        >
          {{t}}
        </button>
        <span style="margin-left: auto; font-size: 0.85rem; color: var(--text-muted);">
          Showing <strong>{{filteredPackages().length}}</strong> of {{packages.length}} packages
        </span>
      </div>
    </div>
  </div>'''

    new_controls = '''  <!-- Sticky Controls Bar (Two tidy rows) -->
  <div class="travel-controls-bar">
    <div class="container">
      <!-- Row 1: Segmented control, wider search (flex-grow), Clear button -->
      <div class="travel-filter-row-1">
        <div class="segmented-control" style="display: inline-flex; background: var(--surface); border: 1px solid var(--border); border-radius: 999px; padding: 4px; flex-shrink: 0;">
          <button type="button" ng-click="typeFilter = 'all'; syncUrl()" ng-style="typeFilter === 'all' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">All</button>
          <button type="button" ng-click="typeFilter = 'domestic'; syncUrl()" ng-style="typeFilter === 'domestic' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">Domestic</button>
          <button type="button" ng-click="typeFilter = 'international'; syncUrl()" ng-style="typeFilter === 'international' ? {'background':'var(--brand-600)','color':'#FFF'} : {'color':'var(--text-body)'}" style="padding: 6px 18px; border-radius: 999px; border: none; font-weight: 600; font-size: 0.85rem; cursor: pointer; background: transparent;">International</button>
        </div>

        <div style="flex: 1; min-width: 200px;">
          <input
            type="text"
            ng-model="searchQuery"
            ng-change="syncUrl()"
            placeholder="Search destination or package..."
            class="form-input"
            style="padding: 8px 16px; font-size: 0.9rem; border-radius: 999px; width: 100%; height: 42px;"
          />
        </div>

        <button type="button" class="btn btn-secondary btn-sm" ng-click="clearFilters()" style="padding: 8px 16px; font-size: 0.85rem; flex-shrink: 0;">
          Clear
        </button>
      </div>

      <!-- Row 2: Duration, Budget, Sort dropdowns, scrollable theme chips, counter -->
      <div class="travel-filter-row-2">
        <select ng-model="durationFilter" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 32px 6px 14px; font-size: 0.85rem; border-radius: 10px; width: auto; height: 38px;">
          <option value="all">All Durations</option>
          <option value="up-to-3">Up to 3 nights</option>
          <option value="4-5">4 to 5 nights</option>
          <option value="6+">6+ nights</option>
        </select>

        <select ng-model="budgetFilter" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 32px 6px 14px; font-size: 0.85rem; border-radius: 10px; width: auto; height: 38px;">
          <option value="all">All Budgets</option>
          <option value="under-25k">Under ₹25,000</option>
          <option value="25k-50k">₹25,000 - ₹50,000</option>
          <option value="50k-100k">₹50,000 - ₹1,00,000</option>
          <option value="100k+">₹1,00,000+</option>
        </select>

        <select ng-model="sortBy" ng-change="syncUrl()" class="form-input form-select" style="padding: 6px 32px 6px 14px; font-size: 0.85rem; border-radius: 10px; width: auto; height: 38px;">
          <option value="popular">Most Popular</option>
          <option value="price-asc">Price: Low to High</option>
          <option value="price-desc">Price: High to Low</option>
          <option value="duration">Duration</option>
        </select>

        <div class="travel-theme-scroll-wrap">
          <button
            type="button"
            ng-repeat="t in themes"
            ng-click="themeFilter = (themeFilter === t ? 'all' : t); syncUrl()"
            ng-style="themeFilter === t ? {'background':'var(--brand-600)','color':'#FFF','border-color':'var(--brand-600)'} : {'background':'var(--white)','color':'var(--text-body)','border-color':'var(--border)'}"
            style="padding: 4px 12px; border-radius: 999px; border: 1px solid var(--border); font-size: 0.78rem; font-weight: 600; cursor: pointer; white-space: nowrap; transition: all 0.2s ease;"
          >
            {{t}}
          </button>
        </div>

        <span style="font-size: 0.85rem; color: var(--text-muted); white-space: nowrap; margin-left: auto;">
          Showing <strong>{{filteredPackages().length}}</strong> of {{packages.length}} packages
        </span>
      </div>
    </div>
  </div>'''
    content = content.replace(old_controls, new_controls)

    # 3. Add clamp classes to travel card title and destination
    old_card_head = '''        <!-- Card Body -->
        <div style="padding: 24px; display: flex; flex-direction: column; flex: 1;">
          <h3 style="font-size: 1.25rem; font-weight: 800; color: var(--text-strong); margin-bottom: 6px;">{{pkg.title}}</h3>
          <p style="font-size: 0.85rem; color: var(--brand-700); font-weight: 600; margin-bottom: 12px;">
            &#128205; {{pkg.destinations.join(' &middot; ')}}
          </p>'''

    new_card_head = '''        <!-- Card Body -->
        <div style="padding: 24px; display: flex; flex-direction: column; flex: 1;">
          <h3 class="travel-card-title" style="font-size: 1.25rem; font-weight: 800; color: var(--text-strong); margin-bottom: 6px; line-height: 1.3;">{{pkg.title}}</h3>
          <p class="travel-card-dest" style="font-size: 0.85rem; color: var(--brand-700); font-weight: 600; margin-bottom: 12px;">
            &#128205; {{pkg.destinations.join(' &middot; ')}}
          </p>'''
    content = content.replace(old_card_head, new_card_head)

    with open('views/travel.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/travel.html updated successfully!')

def update_contact_view():
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # Form fields with placeholder=" " and label after input
    # First Name
    content = re.sub(
        r'<div class="form-field-group" ng-class="\{\'has-value\': !!formData\.firstName, \'has-error\': touchedFields\.firstName && fieldErrors\.firstName\}">\s*<label class="form-floating-label">First Name \*</label>\s*<input type="text" ng-model="formData\.firstName" ng-blur="onFieldBlur\(\'firstName\'\)" class="form-input" required>',
        r'<div class="form-field-group" ng-class="{\'has-value\': !!formData.firstName, \'has-error\': touchedFields.firstName && fieldErrors.firstName}">\n                <input type="text" id="contact-first" ng-model="formData.firstName" ng-blur="onFieldBlur(\'firstName\')" class="form-input" placeholder=" " required>\n                <label for="contact-first" class="form-floating-label">First Name *</label>',
        content
    )
    # Last Name
    content = re.sub(
        r'<div class="form-field-group" ng-class="\{\'has-value\': !!formData\.lastName, \'has-error\': touchedFields\.lastName && fieldErrors\.lastName\}">\s*<label class="form-floating-label">Last Name \*</label>\s*<input type="text" ng-model="formData\.lastName" ng-blur="onFieldBlur\(\'lastName\'\)" class="form-input" required>',
        r'<div class="form-field-group" ng-class="{\'has-value\': !!formData.lastName, \'has-error\': touchedFields.lastName && fieldErrors.lastName}">\n                <input type="text" id="contact-last" ng-model="formData.lastName" ng-blur="onFieldBlur(\'lastName\')" class="form-input" placeholder=" " required>\n                <label for="contact-last" class="form-floating-label">Last Name *</label>',
        content
    )
    # Mobile
    content = re.sub(
        r'<div class="form-field-group" ng-class="\{\'has-value\': !!formData\.mobile, \'has-error\': touchedFields\.mobile && fieldErrors\.mobile\}">\s*<label class="form-floating-label">Mobile Number \*</label>\s*<div class="mobile-input-wrapper">\s*<span class="mobile-country-code">\+91</span>\s*<input type="tel" ng-model="formData\.mobile" ng-blur="onFieldBlur\(\'mobile\'\)" placeholder="98765 43210" maxlength="10" class="form-input mobile-input" required>\s*</div>',
        r'<div class="form-field-group" ng-class="{\'has-value\': !!formData.mobile, \'has-error\': touchedFields.mobile && fieldErrors.mobile}">\n                <div class="mobile-input-wrapper">\n                  <span class="mobile-country-code">+91</span>\n                  <input type="tel" id="contact-mobile" ng-model="formData.mobile" ng-blur="onFieldBlur(\'mobile\')" placeholder=" " maxlength="10" class="form-input mobile-input" required>\n                </div>\n                <label for="contact-mobile" class="form-floating-label phone-floating-label">Mobile Number *</label>',
        content
    )
    # Email
    content = re.sub(
        r'<div class="form-field-group" ng-class="\{\'has-value\': !!formData\.email, \'has-error\': touchedFields\.email && fieldErrors\.email\}">\s*<label class="form-floating-label">Email Address \*</label>\s*<input type="email" ng-model="formData\.email" ng-blur="onFieldBlur\(\'email\'\)" placeholder="name@business\.com" class="form-input" required>',
        r'<div class="form-field-group" ng-class="{\'has-value\': !!formData.email, \'has-error\': touchedFields.email && fieldErrors.email}">\n                <input type="email" id="contact-email" ng-model="formData.email" ng-blur="onFieldBlur(\'email\')" placeholder=" " class="form-input" required>\n                <label for="contact-email" class="form-floating-label">Email Address *</label>',
        content
    )
    # Checkbox
    old_cb = '''            <!-- Consent -->
            <div class="form-checkbox-group">
              <label class="form-checkbox-label">
                <input type="checkbox" ng-model="formData.consent" required>
                <span class="checkbox-text">I agree to be contacted by Lavira by phone, WhatsApp or email regarding my enquiry.</span>
              </label>
            </div>'''

    new_cb = '''            <!-- Consent Checkbox -->
            <div class="form-checkbox-group" ng-class="{'has-error': touchedFields.consent && fieldErrors.consent}">
              <label class="custom-checkbox-wrapper">
                <input
                  type="checkbox"
                  name="consent"
                  ng-model="formData.consent"
                  required
                  class="custom-checkbox-input"
                />
                <span class="custom-checkbox-box" aria-hidden="true">
                  <svg class="custom-checkbox-check" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="20 6 9 17 4 12"></polyline>
                  </svg>
                </span>
                <span class="custom-checkbox-label">
                  I agree to be contacted by Lavira by phone, WhatsApp or email regarding my enquiry.
                </span>
              </label>
              <span ng-if="touchedFields.consent && fieldErrors.consent" class="form-field-error-text">{{fieldErrors.consent}}</span>
            </div>'''
    content = content.replace(old_cb, new_cb)

    with open('views/contact.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('views/contact.html updated successfully!')

def update_index_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Navbar: Remove Contact item and add is-active bindings
    # Look for nav-menu
    old_nav = '''        <ul class="nav-menu">
          <li>
            <a href="#/" class="nav-link" ng-click="scrollToTop()">Home</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('services', $event)" href="#services" class="nav-link">Services</a>
          </li>

          <!-- Travel Dropdown -->
          <li class="nav-item-dropdown" ng-class="{'is-open': isTravelDropdownOpen}">
            <button
              type="button"
              class="nav-link nav-dropdown-trigger"
              ng-click="toggleTravelDropdown($event)"
              aria-expanded="{{isTravelDropdownOpen ? 'true' : 'false'}}"
              aria-haspopup="true"
            >
              <span>Travel</span>
              <span class="nav-dropdown-chevron" aria-hidden="true">&#9662;</span>
            </button>
            <ul class="nav-dropdown-menu" role="menu">
              <li role="none">
                <a href="#/travel" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">All Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?type=domestic" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">Domestic Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?type=international" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">International Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?package=custom" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">Custom Trip</a>
              </li>
            </ul>
          </li>

          <!-- Gift Cards Nav Item -->
          <li>
            <a href="#/gift-cards" class="nav-link">Gift Cards</a>
          </li>

          <!-- Roles Dropdown -->
          <li class="nav-item-dropdown" ng-class="{'is-open': isRolesDropdownOpen}">
            <button
              type="button"
              class="nav-link nav-dropdown-trigger"
              ng-click="toggleRolesDropdown($event)"
              aria-expanded="{{isRolesDropdownOpen ? 'true' : 'false'}}"
              aria-haspopup="true"
            >
              <span>Roles</span>
              <span class="nav-dropdown-chevron" aria-hidden="true">&#9662;</span>
            </button>
            <ul class="nav-dropdown-menu" role="menu">
              <li role="none">
                <a ng-click="navigateToRole('whitelabel', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Whitelabel</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('master-distributor', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Master Distributor</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('distributor', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Distributor</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('retailer', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Retailer / Agent</a>
              </li>
            </ul>
          </li>

          <li>
            <a ng-click="scrollToAnchor('how-we-work', $event)" href="#how-we-work" class="nav-link">How We Work</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('faq', $event)" href="#faq" class="nav-link">FAQ</a>
          </li>
          <li>
            <a href="#/contact" class="nav-link">Contact</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('hero', $event)" href="#hero" class="btn btn-primary" style="padding: 8px 22px; font-size: 0.88rem; border-radius: 999px;">
              Talk to us &rarr;
            </a>
          </li>
        </ul>'''

    new_nav = '''        <ul class="nav-menu">
          <li>
            <a href="#/" class="nav-link" ng-class="{'is-active': isActive('/', 'hero')}" ng-click="scrollToTop()">Home</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('services', $event)" href="#services" class="nav-link" ng-class="{'is-active': isActive('/', 'services')}">Services</a>
          </li>

          <!-- Travel Dropdown -->
          <li class="nav-item-dropdown" ng-class="{'is-open': isTravelDropdownOpen}">
            <button
              type="button"
              class="nav-link nav-dropdown-trigger"
              ng-class="{'is-active': isActive('/travel')}"
              ng-click="toggleTravelDropdown($event)"
              aria-expanded="{{isTravelDropdownOpen ? 'true' : 'false'}}"
              aria-haspopup="true"
            >
              <span>Travel</span>
              <span class="nav-dropdown-chevron" aria-hidden="true">&#9662;</span>
            </button>
            <ul class="nav-dropdown-menu" role="menu">
              <li role="none">
                <a href="#/travel" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">All Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?type=domestic" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">Domestic Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?type=international" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">International Packages</a>
              </li>
              <li role="none">
                <a href="#/travel?package=custom" role="menuitem" class="nav-dropdown-link" ng-click="closeAllDropdowns()">Custom Trip</a>
              </li>
            </ul>
          </li>

          <!-- Gift Cards Nav Item -->
          <li>
            <a href="#/gift-cards" class="nav-link" ng-class="{'is-active': isActive('/gift-cards')}">Gift Cards</a>
          </li>

          <!-- Roles Dropdown -->
          <li class="nav-item-dropdown" ng-class="{'is-open': isRolesDropdownOpen}">
            <button
              type="button"
              class="nav-link nav-dropdown-trigger"
              ng-class="{'is-active': isActive('/', 'roles')}"
              ng-click="toggleRolesDropdown($event)"
              aria-expanded="{{isRolesDropdownOpen ? 'true' : 'false'}}"
              aria-haspopup="true"
            >
              <span>Roles</span>
              <span class="nav-dropdown-chevron" aria-hidden="true">&#9662;</span>
            </button>
            <ul class="nav-dropdown-menu" role="menu">
              <li role="none">
                <a ng-click="navigateToRole('whitelabel', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Whitelabel</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('master-distributor', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Master Distributor</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('distributor', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Distributor</a>
              </li>
              <li role="none">
                <a ng-click="navigateToRole('retailer', $event)" href="#roles" role="menuitem" class="nav-dropdown-link">Retailer / Agent</a>
              </li>
            </ul>
          </li>

          <li>
            <a ng-click="scrollToAnchor('how-we-work', $event)" href="#how-we-work" class="nav-link" ng-class="{'is-active': isActive('/', 'how-we-work')}">How We Work</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('faq', $event)" href="#faq" class="nav-link" ng-class="{'is-active': isActive('/', 'faq')}">FAQ</a>
          </li>
          <li>
            <a ng-click="scrollToAnchor('hero', $event)" href="#hero" class="btn btn-primary" style="padding: 8px 22px; font-size: 0.88rem; border-radius: 999px;">
              Talk to us &rarr;
            </a>
          </li>
        </ul>'''
    content = content.replace(old_nav, new_nav)

    # 2. Mobile drawer: Remove Contact item
    old_mob = '''        <li><a ng-click="scrollToAnchor('faq', $event); closeMobileMenu()" href="#faq" style="color: var(--text-strong); text-decoration: none;">FAQ</a></li>
        <li><a href="#/contact" ng-click="closeMobileMenu()" style="color: var(--text-strong); text-decoration: none;">Contact</a></li>'''
    new_mob = '''        <li><a ng-click="scrollToAnchor('faq', $event); closeMobileMenu()" href="#faq" style="color: var(--text-strong); text-decoration: none;">FAQ</a></li>'''
    content = content.replace(old_mob, new_mob)

    # 3. Footer: Unbold travel/gift links, rename Mobile Recharge API to Mobile Recharge, split Partner Support & Analytics
    old_footer_serv = '''        <!-- Column 3: Services & Holiday & Gift Cards -->
        <div class="footer-col">
          <h3 class="footer-col-title">Services &amp; Offerings</h3>
          <ul class="footer-links-list footer-services-list">
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Mobile Recharge API</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> DTH Recharge</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Electricity &amp; Bill Payments</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Utility &amp; Fee Payments</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Insurance Services</a></li>
            <li><a href="#/travel" class="footer-nav-link" style="color: var(--brand-300); font-weight: 600;"><span class="footer-chevron">&rsaquo;</span> Plan a Trip / Holiday Packages</a></li>
            <li><a href="#/gift-cards" class="footer-nav-link" style="color: var(--brand-300); font-weight: 600;"><span class="footer-chevron">&rsaquo;</span> Browse Gift Cards</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Partner Support &amp; Analytics</a></li>
          </ul>
        </div>'''

    new_footer_serv = '''        <!-- Column 3: Services & Offerings (Consistent weight) -->
        <div class="footer-col">
          <h3 class="footer-col-title">Services &amp; Offerings</h3>
          <ul class="footer-links-list footer-services-list">
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Mobile Recharge</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> DTH Recharge</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Electricity &amp; Bill Payments</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Utility &amp; Fee Payments</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Insurance Services</a></li>
            <li><a href="#/travel" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Plan a Trip / Holiday Packages</a></li>
            <li><a href="#/gift-cards" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Browse Gift Cards</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Partner Support</a></li>
            <li><a ng-click="scrollToAnchor('services', $event)" href="#services" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Analytics &amp; Reports</a></li>
          </ul>
        </div>'''
    content = content.replace(old_footer_serv, new_footer_serv)

    # 4. Synchronize inline <script type="text/ng-template">
    with open('views/home.html', 'r', encoding='utf-8') as f:
        home_html = f.read()
    with open('views/travel.html', 'r', encoding='utf-8') as f:
        travel_html = f.read()
    with open('views/contact.html', 'r', encoding='utf-8') as f:
        contact_html = f.read()

    # Replace views/home.html inline template
    content = re.sub(
        r'<script type="text/ng-template" id="views/home\.html">.*?</script>',
        '<script type="text/ng-template" id="views/home.html">\n' + home_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )

    # Replace views/travel.html inline template
    content = re.sub(
        r'<script type="text/ng-template" id="views/travel\.html">.*?</script>',
        '<script type="text/ng-template" id="views/travel.html">\n' + travel_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )

    # Replace views/contact.html inline template
    content = re.sub(
        r'<script type="text/ng-template" id="views/contact\.html">.*?</script>',
        '<script type="text/ng-template" id="views/contact.html">\n' + contact_html + '\n  </script>',
        content,
        flags=re.DOTALL
    )

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('index.html updated and synchronized successfully!')

if __name__ == '__main__':
    update_home_view()
    update_travel_view()
    update_contact_view()
    update_index_html()

