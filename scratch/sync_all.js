const fs = require('fs');

let index = fs.readFileSync('index.html', 'utf8');

function replaceTemplate(id, file) {
  const templateContent = fs.readFileSync(file, 'utf8');
  const startTag = `<script type="text/ng-template" id="${id}">`;
  const s = index.indexOf(startTag);
  if (s === -1) {
    console.error(`Start tag not found for ${id}`);
    return;
  }
  const e = index.indexOf('</script>', s);
  if (e === -1) {
    console.error(`End tag not found for ${id}`);
    return;
  }
  index = index.slice(0, s) + startTag + '\n' + templateContent + '\n  ' + index.slice(e);
  console.log(`Synced template: ${id}`);
}

replaceTemplate('views/home.html', 'views/home.html');
replaceTemplate('views/travel.html', 'views/travel.html');
replaceTemplate('views/gift-cards.html', 'views/gift-cards.html');
replaceTemplate('views/gift-card-detail.html', 'views/gift-card-detail.html');

// Replace the shared modal
const modalStartMarker = '<!-- ==========================================================================\n       SHARED REUSABLE ENQUIRY POPUP MODAL';
const modalStartMarkerAlt = 'class="shared-modal-backdrop"';

const sModal = index.indexOf(modalStartMarkerAlt);
const commentBefore = index.lastIndexOf('<!--', sModal);
const modalReplaceStart = commentBefore !== -1 && (sModal - commentBefore < 200) ? commentBefore : sModal;
const eModal = index.indexOf('</body>');

const newModalMarkup = `<!-- ==========================================================================
       SHARED REUSABLE ENQUIRY POPUP MODAL (Travel & Gift Card Variants)
       Compact 400px width, 20px padding, fits in 720px height without scrollbar
       ========================================================================== -->
  <div
    class="shared-modal-backdrop"
    ng-if="isModalOpen"
    ng-click="handleBackdropClick($event)"
    role="dialog"
    aria-modal="true"
    aria-labelledby="modal-title"
  >
    <div class="shared-modal-dialog" ng-click="$event.stopPropagation()">
      <!-- Modal Header (16px semibold + 32px close button) -->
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

      <!-- 56px High Summary Strip (Thumbnail + Name + Subtitle) -->
      <div class="modal-summary-strip" ng-if="modalVariant === 'travel' && modalData.title">
        <div class="modal-summary-thumb-box" ng-bind-html="modalData.trustedSvg" aria-label="{{modalData.alt}}" role="img"></div>
        <div class="modal-summary-text">
          <h3 class="modal-summary-name">{{modalData.title}}</h3>
          <p class="modal-summary-sub">
            <span ng-if="modalData.destination">{{modalData.destination}}</span>
            <span ng-if="modalData.destination && modalData.duration"> &bull; </span>
            <span ng-if="modalData.duration">{{modalData.duration}}</span>
          </p>
        </div>
      </div>

      <div class="modal-summary-strip" ng-if="modalVariant === 'gift_card' && modalData.name">
        <div class="modal-summary-thumb-box">
          <img
            ng-if="modalData.image && modalData.fitMode === 'cover'"
            ng-src="{{modalData.image}}"
            alt="{{modalData.name}}"
            class="giftcard-img-cover"
          />
          <img
            ng-if="modalData.image && modalData.fitMode !== 'cover'"
            ng-src="{{modalData.image}}"
            alt="{{modalData.name}}"
            class="giftcard-img-contain"
          />
          <div ng-if="!modalData.image" style="font-size: 11px; font-weight: 700; color: var(--brand-700);">
            {{modalData.name.slice(0, 2)}}
          </div>
        </div>
        <div class="modal-summary-text">
          <h3 class="modal-summary-name">{{modalData.name}} Gift Card</h3>
          <p class="modal-summary-sub">Value: ₹{{modalData.amount | number:0}}</p>
        </div>
      </div>

      <!-- Modal Body (Pre-success) -->
      <div class="shared-modal-body" ng-if="!modalState.isSuccess">
        <form name="sharedModalForm" ng-submit="submitModal($event)" novalidate>
          <!-- Honeypot -->
          <input type="text" name="b_url" ng-model="modalForm.honeypot" style="display:none !important;" tabindex="-1" autocomplete="off">

          <div class="modal-fields-stack">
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

            <!-- Row 4 Travel: Preferred travel month & Travellers (in one row) -->
            <div class="form-2col-row" ng-if="modalVariant === 'travel'">
              <div class="form-group-static">
                <label for="m-month" class="static-field-label">Travel month <span style="font-weight: 400; color: var(--text-muted);">(Optional)</span></label>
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

            <!-- Row 4 Gift Card: Quantity Stepper (1 row) -->
            <div class="form-group-static" ng-if="modalVariant === 'gift_card'">
              <label class="static-field-label">Quantity</label>
              <div class="stepper-control-box">
                <button type="button" class="stepper-btn-action" ng-click="decrementQuantity()" aria-label="Decrease quantity">-</button>
                <span class="stepper-val-display">{{modalForm.quantity}}</span>
                <button type="button" class="stepper-btn-action" ng-click="incrementQuantity()" aria-label="Increase quantity">+</button>
              </div>
            </div>

            <!-- Collapsible Note Toggle Link & 3-line Textarea (Collapsed by default) -->
            <div class="form-group-static">
              <button type="button" class="modal-note-toggle-btn" ng-click="toggleModalNote($event)">
                {{showModalNote ? '- Remove note' : '+ Add a note (optional)'}}
              </button>
              <textarea
                ng-show="showModalNote"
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

            <!-- General Error Message -->
            <div ng-if="modalState.errorMessage" style="background: #FFF1F2; border: 1px solid #FECDD3; color: #BE123C; padding: 8px 12px; border-radius: 8px; font-size: 12px;">
              {{modalState.errorMessage}}
            </div>

            <!-- Submit Action Footer -->
            <div>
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

      <!-- Success State -->
      <div class="modal-success-box" ng-if="modalState.isSuccess">
        <div class="modal-success-icon" aria-hidden="true">&#10003;</div>
        <h3 class="modal-success-title">Thank you, {{modalForm.firstName}}!</h3>
        <p class="modal-success-ref" ng-if="modalState.reference">Reference: <strong>{{modalState.reference}}</strong></p>
        <p class="modal-success-msg">Our team will contact you soon.</p>
        <button type="button" class="modal-success-close-btn" ng-click="closeModal()">
          Close
        </button>
      </div>
    </div>
  </div>
\n`;

index = index.slice(0, modalReplaceStart) + newModalMarkup + '\n' + index.slice(eModal);
fs.writeFileSync('index.html', index, 'utf8');
console.log('Successfully synchronized all templates and new modal into index.html');

