const fs = require('fs');
const path = require('path');

const indexPath = path.join(__dirname, '..', 'index.html');
let content = fs.readFileSync(indexPath, 'utf8');

// 1. Replace Travel Dropdown with simple link
const travelDropdownRegex = /<!-- Travel Dropdown -->[\s\S]*?<\/li>\s*(?=<!-- Gift Cards Nav Item -->)/;
const simpleTravelNav = `<!-- Travel Nav Item (Plain Link, No Dropdown) -->
          <li>
            <a href="#/travel" class="nav-link" ng-class="{'is-active': isActive('/travel')}">Travel</a>
          </li>
          `;

if (travelDropdownRegex.test(content)) {
  content = content.replace(travelDropdownRegex, simpleTravelNav);
  console.log('Replaced Travel dropdown in navbar.');
} else {
  console.warn('Travel dropdown regex did not match!');
}

// 2. Mobile drawer Travel link
content = content.replace(
  '<li><a href="#/travel" ng-click="closeMobileMenu()" style="color: var(--text-strong); text-decoration: none;">Travel Packages</a></li>',
  '<li><a href="#/travel" ng-click="closeMobileMenu()" style="color: var(--text-strong); text-decoration: none;">Travel</a></li>'
);

// 3. Footer links
content = content.replace(
  '<li><a href="#/travel" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Plan a Trip / Holiday Packages</a></li>',
  '<li><a href="#/travel" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Travel Packages</a></li>'
);
content = content.replace(
  '<li><a href="#/gift-cards" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Browse Gift Cards</a></li>',
  '<li><a href="#/gift-cards" class="footer-nav-link"><span class="footer-chevron">&rsaquo;</span> Gift Cards</a></li>'
);

// Clean open graph / meta
content = content.replace(
  'domestic &amp; international tours',
  'holiday tour packages'
);

// 4. Update inlined templates
function replaceTemplate(id, file) {
  const filePath = path.join(__dirname, '..', file);
  const templateContent = fs.readFileSync(filePath, 'utf8');
  const regex = new RegExp(`(<script type="text/ng-template" id="${id}">)[\\s\\S]*?(<\\/script>)`);
  if (regex.test(content)) {
    content = content.replace(regex, `$1\n${templateContent}\n$2`);
    console.log(`Updated inline template: ${id}`);
  } else {
    console.warn(`Inline template ${id} not found!`);
  }
}

replaceTemplate('views/home.html', 'views/home.html');
replaceTemplate('views/travel.html', 'views/travel.html');
replaceTemplate('views/gift-cards.html', 'views/gift-cards.html');
replaceTemplate('views/contact.html', 'views/contact.html');

// Remove travel-detail inline template
const travelDetailRegex = /<script type="text\/ng-template" id="views\/travel-detail\.html">[\s\S]*?<\/script>\s*/;
if (travelDetailRegex.test(content)) {
  content = content.replace(travelDetailRegex, '');
  console.log('Removed inline template: views/travel-detail.html');
}

// Add gift-card-detail inline template if not already present
if (!content.includes('id="views/gift-card-detail.html"')) {
  const detailHtml = fs.readFileSync(path.join(__dirname, '..', 'views', 'gift-card-detail.html'), 'utf8');
  const insertMarker = '</script>\n\n  <!-- Contact Page View Template';
  const insertMarkerLf = '</script>\n\n  <!-- Contact Page View Template';
  const insertMarkerCrLf = '</script>\r\n\r\n  <!-- Contact Page View Template';
  const detailTemplate = `\n  <script type="text/ng-template" id="views/gift-card-detail.html">\n${detailHtml}\n  </script>\n\n`;

  if (content.includes(insertMarkerCrLf)) {
    content = content.replace(insertMarkerCrLf, '</script>\r\n' + detailTemplate + '  <!-- Contact Page View Template');
    console.log('Added inline template: views/gift-card-detail.html (CRLF)');
  } else if (content.includes(insertMarkerLf)) {
    content = content.replace(insertMarkerLf, '</script>\n' + detailTemplate + '  <!-- Contact Page View Template');
    console.log('Added inline template: views/gift-card-detail.html (LF)');
  } else {
    // Insert before contact template
    const contactIdx = content.indexOf('id="views/contact.html"');
    if (contactIdx !== -1) {
      const scriptStart = content.lastIndexOf('<script', contactIdx);
      content = content.substring(0, scriptStart) + detailTemplate + content.substring(scriptStart);
      console.log('Added inline template: views/gift-card-detail.html (fallback)');
    }
  }
}

// 5. Add Shared Reusable Popup Modal markup before </body>
const modalMarkup = `
  <!-- =========================================================================
       SHARED REUSABLE POPUP MODAL (Travel & Gift Card Variants)
       ========================================================================= -->
  <div
    class="shared-modal-backdrop"
    ng-if="isModalOpen"
    ng-click="handleBackdropClick($event)"
    role="dialog"
    aria-modal="true"
    aria-labelledby="modal-title"
  >
    <div class="shared-modal-dialog" ng-click="$event.stopPropagation()">
      <!-- Modal Header -->
      <div class="shared-modal-header">
        <h2 id="modal-title" class="shared-modal-title">
          {{modalVariant === 'travel' ? 'Enquire about this package' : 'Enquire about this gift card'}}
        </h2>
        <button
          type="button"
          class="shared-modal-close-btn"
          ng-click="closeModal()"
          aria-label="Close dialog"
        >&times;</button>
      </div>

      <!-- Travel Variant Summary Block -->
      <div class="modal-summary-block" ng-if="modalVariant === 'travel' && modalData.title">
        <div class="modal-summary-thumb" ng-bind-html="modalData.trustedSvg" aria-label="{{modalData.alt}}" role="img"></div>
        <div class="modal-summary-info">
          <h3 class="modal-summary-heading">{{modalData.title}}</h3>
          <span class="modal-summary-badge" ng-if="modalData.duration">{{modalData.duration}}</span>
        </div>
      </div>

      <!-- Gift Card Variant Summary Block -->
      <div class="modal-summary-block" ng-if="modalVariant === 'gift_card' && modalData.name">
        <div class="modal-summary-thumb">
          <img ng-if="modalData.image" ng-src="{{modalData.image}}" alt="{{modalData.name}}" />
          <div ng-if="!modalData.image" class="brand-tile-placeholder" style="padding: 4px;">
            <span style="font-size: 11px; font-weight: 700; color: var(--brand-800);">{{modalData.name}}</span>
          </div>
        </div>
        <div class="modal-summary-info">
          <h3 class="modal-summary-heading">{{modalData.name}} Gift Card</h3>
          <span class="modal-summary-badge">Value: ₹{{modalData.amount | number:0}}</span>
        </div>
      </div>

      <!-- Form Body (Pre-success) -->
      <div class="shared-modal-body" ng-if="!modalState.isSuccess">
        <form name="sharedModalForm" ng-submit="submitModal($event)" novalidate>
          <!-- Honeypot -->
          <input type="text" name="b_url" ng-model="modalForm.honeypot" style="display:none !important;" tabindex="-1" autocomplete="off">

          <div style="display: flex; flex-direction: column; gap: 14px;">
            <!-- Row 1: First Name & Last Name (2 cols) -->
            <div class="form-2col-row">
              <div class="form-group-static">
                <label for="m-fname" class="static-field-label">First Name *</label>
                <input
                  type="text"
                  id="m-fname"
                  ng-model="modalForm.firstName"
                  class="static-field-input"
                  required
                  placeholder="e.g. Rahul"
                />
                <span class="modal-field-error" ng-if="modalErrors.firstName">{{modalErrors.firstName}}</span>
              </div>
              <div class="form-group-static">
                <label for="m-lname" class="static-field-label">Last Name *</label>
                <input
                  type="text"
                  id="m-lname"
                  ng-model="modalForm.lastName"
                  class="static-field-input"
                  required
                  placeholder="e.g. Sharma"
                />
                <span class="modal-field-error" ng-if="modalErrors.lastName">{{modalErrors.lastName}}</span>
              </div>
            </div>

            <!-- Row 2: Mobile Number (+91) -->
            <div class="form-group-static">
              <label for="m-mobile" class="static-field-label">Mobile Number *</label>
              <div class="phone-static-wrap">
                <span class="phone-prefix-static">+91</span>
                <input
                  type="tel"
                  id="m-mobile"
                  ng-model="modalForm.mobile"
                  class="phone-static-input"
                  placeholder="10-digit number"
                  maxlength="10"
                  required
                />
              </div>
              <span class="modal-field-error" ng-if="modalErrors.mobile">{{modalErrors.mobile}}</span>
            </div>

            <!-- Row 3: Email Address -->
            <div class="form-group-static">
              <label for="m-email" class="static-field-label">Email Address *</label>
              <input
                type="email"
                id="m-email"
                ng-model="modalForm.email"
                class="static-field-input"
                placeholder="name@example.com"
                required
              />
              <span class="modal-field-error" ng-if="modalErrors.email">{{modalErrors.email}}</span>
            </div>

            <!-- Travel Variant Fields -->
            <div ng-if="modalVariant === 'travel'" style="display: flex; flex-direction: column; gap: 14px;">
              <!-- City (Optional) -->
              <div class="form-group-static">
                <label for="m-city" class="static-field-label">City <span style="font-weight: 400; color: var(--text-muted);">(Optional)</span></label>
                <input
                  type="text"
                  id="m-city"
                  ng-model="modalForm.city"
                  class="static-field-input"
                  placeholder="e.g. Mumbai"
                />
              </div>

              <!-- Travel Month & Travellers -->
              <div class="form-2col-row">
                <div class="form-group-static">
                  <label for="m-month" class="static-field-label">Preferred travel month <span style="font-weight: 400; color: var(--text-muted);">(Optional)</span></label>
                  <input
                    type="month"
                    id="m-month"
                    ng-model="modalForm.travelMonth"
                    class="static-field-input"
                  />
                </div>
                <div class="form-group-static">
                  <label class="static-field-label">Travellers</label>
                  <div class="stepper-control-box">
                    <button type="button" class="stepper-btn-action" ng-click="decrementTravellers()" aria-label="Decrease travellers">-</button>
                    <span class="stepper-val-display">{{modalForm.travellers}}</span>
                    <button type="button" class="stepper-btn-action" ng-click="incrementTravellers()" aria-label="Increase travellers">+</button>
                  </div>
                </div>
              </div>
            </div>

            <!-- Gift Card Variant Fields -->
            <div ng-if="modalVariant === 'gift_card'" style="display: flex; flex-direction: column; gap: 14px;">
              <!-- Quantity Stepper -->
              <div class="form-group-static">
                <label class="static-field-label">Quantity</label>
                <div class="stepper-control-box">
                  <button type="button" class="stepper-btn-action" ng-click="decrementQuantity()" aria-label="Decrease quantity">-</button>
                  <span class="stepper-val-display">{{modalForm.quantity}}</span>
                  <button type="button" class="stepper-btn-action" ng-click="incrementQuantity()" aria-label="Increase quantity">+</button>
                </div>
              </div>
            </div>

            <!-- Message (Optional, max 300) -->
            <div class="form-group-static">
              <label for="m-msg" class="static-field-label">
                Message <span style="font-weight: 400; color: var(--text-muted);">(Optional, max 300 characters)</span>
              </label>
              <textarea
                id="m-msg"
                ng-model="modalForm.message"
                class="static-field-textarea"
                maxlength="300"
                placeholder="Any specific requests or preferences..."
              ></textarea>
            </div>

            <!-- Consent Checkbox -->
            <label class="modal-checkbox-row">
              <input type="checkbox" ng-model="modalForm.consent" required />
              <span>I agree to be contacted by Lavira regarding this enquiry. *</span>
            </label>
            <span class="modal-field-error" ng-if="modalErrors.consent">{{modalErrors.consent}}</span>

            <!-- General Error -->
            <div ng-if="modalState.errorMessage" style="background: #FFF1F2; border: 1px solid #FECDD3; color: #BE123C; padding: 10px 14px; border-radius: 10px; font-size: 13px;">
              {{modalState.errorMessage}}
            </div>

            <!-- Submit Action Footer -->
            <div class="modal-action-footer">
              <button
                type="submit"
                class="modal-callback-btn"
                ng-disabled="modalState.isSubmitting"
              >
                {{modalState.isSubmitting ? 'Sending Request...' : 'Request a Callback'}}
              </button>
              <p class="modal-under-note">Our team will contact you shortly.</p>
            </div>
          </div>
        </form>
      </div>

      <!-- Success State View -->
      <div class="modal-success-box" ng-if="modalState.isSuccess">
        <div class="modal-success-icon" aria-hidden="true">&#10003;</div>
        <h3 class="modal-success-title">Thank you, {{modalForm.firstName}}!</h3>
        <p class="modal-success-ref">Reference: {{modalState.reference}}</p>
        <p class="modal-success-msg">Our team will contact you soon.</p>
        <button type="button" class="modal-success-close-btn" ng-click="closeModal()">
          Close
        </button>
      </div>
    </div>
  </div>
`;

if (!content.includes('class="shared-modal-backdrop"')) {
  content = content.replace('</body>', modalMarkup + '\n</body>');
  console.log('Added shared modal markup before </body>');
}

fs.writeFileSync(indexPath, content, 'utf8');
console.log('Successfully updated index.html! New length:', content.length);

