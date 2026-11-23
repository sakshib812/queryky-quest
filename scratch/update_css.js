const fs = require('fs');
const path = require('path');

const cssPath = path.join(__dirname, '..', 'css', 'style.css');
const content = fs.readFileSync(cssPath, 'utf8');

const marker1 = '/* ==========================================================================\r\n   TRAVEL PACKAGES REDESIGN (/travel)\r\n   ========================================================================== */';
const marker2 = '/* ==========================================================================\n   TRAVEL PACKAGES REDESIGN (/travel)\n   ========================================================================== */';

let idx = content.indexOf(marker1);
if (idx === -1) idx = content.indexOf(marker2);
if (idx === -1) {
  console.error('Marker not found!');
  process.exit(1);
}

const newStyles = `/* ==========================================================================
   GLOBAL SCALE ADJUSTMENTS (Prompt Section 2)
   Navbar 56-60px, link text 14px, inputs 44px, cards padding 16-20px radius 16px,
   section padding clamp(40px, 6vw, 72px), stats max 32px, hero form ~440px
   ========================================================================== */

/* Navbar Scale */
.site-header {
  height: var(--header-height, 58px) !important;
  max-width: var(--max-width, 1120px) !important;
  padding: 0 18px !important;
  top: 12px !important;
}

.header-inner {
  height: 100% !important;
}

.nav-link,
.nav-dropdown-trigger {
  font-size: 14px !important;
  padding: 6px 12px !important;
}

.brand-logo-img {
  height: 28px !important;
  width: auto !important;
}

/* Sections Vertical Padding */
section {
  padding: clamp(40px, 5.5vw, 68px) 0 !important;
}

#hero {
  padding-top: calc(var(--header-height, 58px) + 36px) !important;
  padding-bottom: clamp(36px, 5vw, 56px) !important;
}

.hero-contact-card {
  max-width: 440px !important;
  padding: 22px 20px !important;
  border-radius: var(--radius-card, 16px) !important;
}

.hero-title {
  font-size: clamp(28px, 3.4vw, 40px) !important;
  line-height: 1.18 !important;
}

.section-title {
  font-size: clamp(22px, 2.4vw, 28px) !important;
}

/* Inputs & Form Controls */
.form-input,
.static-form-input,
select.form-input,
select.static-form-input {
  height: 44px !important;
  font-size: 14px !important;
  padding: 0 14px !important;
  border-radius: 10px !important;
}

.phone-input-wrap,
.phone-prefix-wrap {
  height: 44px !important;
}

.phone-input-wrap .phone-field,
.phone-prefix-wrap .phone-field {
  height: 44px !important;
  font-size: 14px !important;
}

/* Stats Numbers max 32px */
.stat-number,
.stat-value,
.service-stat-value {
  font-size: clamp(22px, 2.5vw, 32px) !important;
}

/* ==========================================================================
   SIMPLIFIED TRAVEL PACKAGES PAGE (/travel)
   5 destination sections x 2 package cards (10 packages total)
   No filters, no search, no tabs, no prices.
   ========================================================================== */

.travel-simple-page {
  background: var(--white);
  min-height: 80vh;
}

/* Compact Banner (~150px) */
.compact-page-banner {
  background: linear-gradient(135deg, #F8F6FF 0%, #EFEAFD 100%);
  border-bottom: 1px solid var(--border);
  padding: calc(var(--header-height, 58px) + 24px) 0 28px;
  text-align: center;
}

.compact-banner-breadcrumb {
  font-size: 12px;
  color: var(--brand-700);
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
}

.compact-banner-breadcrumb a {
  color: var(--brand-600);
  text-decoration: none;
}

.compact-banner-breadcrumb a:hover {
  text-decoration: underline;
}

.compact-banner-title {
  font-family: var(--font-heading);
  font-size: clamp(22px, 2.6vw, 30px);
  font-weight: 700;
  color: var(--text-strong);
  margin: 0 0 6px 0;
}

.compact-banner-sub {
  font-size: 14px;
  color: var(--text-body);
  margin: 0;
}

/* Destination Sections */
.travel-destinations-container {
  padding: 40px 0 60px;
}

.destination-section {
  margin-bottom: 40px;
}

.destination-section:last-of-type {
  margin-bottom: 32px;
}

.destination-header-row {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 18px;
  border-bottom: 1px solid var(--border);
  padding-bottom: 10px;
}

.destination-name {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.destination-tagline {
  font-size: 13px;
  color: var(--text-muted);
  margin: 0;
}

.destination-cards-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

@media (max-width: 680px) {
  .destination-cards-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }
}

/* Package Card (Small & Clean) */
.simple-package-card {
  background: var(--white);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  box-shadow: 0 4px 16px rgba(83, 54, 168, 0.05);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  box-sizing: border-box;
}

@media (hover: hover) and (pointer: fine) {
  .simple-package-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(83, 54, 168, 0.12);
  }
}

@media (prefers-reduced-motion: reduce) {
  .simple-package-card {
    transition: none !important;
  }
  .simple-package-card:hover {
    transform: none !important;
  }
}

.package-card-img-wrap {
  width: 100%;
  aspect-ratio: 16 / 9;
  max-height: 170px;
  border-radius: 12px;
  overflow: hidden;
  background: var(--surface);
  position: relative;
}

.package-card-img-wrap svg,
.package-card-img-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.35s ease;
}

@media (hover: hover) and (pointer: fine) {
  .simple-package-card:hover .package-card-img-wrap svg,
  .simple-package-card:hover .package-card-img-wrap img {
    transform: scale(1.03);
  }
}

.package-card-content {
  display: flex;
  flex-direction: column;
  flex: 1;
  padding-top: 12px;
}

.package-card-title {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 6px 0;
  line-height: 1.3;
}

.package-duration-pill {
  display: inline-block;
  background: var(--brand-100);
  color: var(--brand-800);
  font-size: 12px;
  font-weight: 600;
  padding: 2px 10px;
  border-radius: 999px;
  width: fit-content;
  margin-bottom: 8px;
}

.package-card-desc {
  font-size: 13px;
  color: var(--text-body);
  line-height: 1.45;
  margin: 0 0 14px 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  min-height: 38px;
  flex: 1;
}

.package-card-enquire-btn {
  width: 100%;
  height: 40px;
  font-size: 14px;
  font-weight: 700;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: opacity 0.2s ease, transform 0.15s ease;
  box-shadow: 0 4px 12px rgba(83, 54, 168, 0.2);
}

.package-card-enquire-btn:hover {
  opacity: 0.94;
}

/* Travel Closing CTA Line */
.travel-closing-cta {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  flex-wrap: wrap;
  margin-top: 16px;
}

.travel-closing-text {
  font-size: 15px;
  color: var(--text-strong);
  font-weight: 500;
  margin: 0;
}

/* ==========================================================================
   GIFT CARDS PAGES (/gift-cards and /gift-cards/:slug)
   ========================================================================== */

/* 4 Category Sections */
.giftcards-category-section {
  margin-bottom: 40px;
}

.giftcards-category-title {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 18px 0;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
}

.giftcards-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 20px;
}

@media (max-width: 1279px) {
  .giftcards-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

@media (max-width: 1023px) {
  .giftcards-grid {
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
  }
}

@media (max-width: 639px) {
  .giftcards-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 14px;
  }
}

/* Brand Card */
.brand-giftcard-tile {
  display: flex;
  flex-direction: column;
  text-decoration: none;
  cursor: pointer;
  outline: none;
  border-radius: 14px;
}

.brand-giftcard-tile:focus-visible {
  outline: 2px solid var(--brand-600);
  outline-offset: 4px;
}

.brand-tile-img-box {
  width: 100%;
  aspect-ratio: 16 / 10;
  border-radius: 14px;
  overflow: hidden;
  background: var(--surface);
  border: 1px solid var(--border);
  box-shadow: 0 4px 14px rgba(83, 54, 168, 0.06);
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  position: relative;
}

@media (hover: hover) and (pointer: fine) {
  .brand-giftcard-tile:hover .brand-tile-img-box {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(83, 54, 168, 0.14);
  }
}

.brand-tile-img-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Neutral lavender placeholder for Blinkit */
.brand-tile-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #F3EFFE 0%, #E4DBFC 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 16px;
  text-align: center;
  box-sizing: border-box;
}

.brand-tile-placeholder-text {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 700;
  color: var(--brand-800);
}

.brand-tile-placeholder-sub {
  font-size: 11px;
  color: var(--brand-600);
  margin-top: 4px;
  font-weight: 500;
}

.brand-card-name {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  margin-top: 8px;
  text-align: center;
}

/* ==========================================================================
   GIFT CARD DETAIL PAGE (/gift-cards/:slug)
   ========================================================================== */

.giftcard-detail-container {
  padding: 32px 0 60px;
}

.giftcard-detail-layout {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 36px;
  align-items: start;
}

@media (max-width: 860px) {
  .giftcard-detail-layout {
    grid-template-columns: 1fr;
    gap: 24px;
  }
}

.detail-left-col {
  display: flex;
  flex-direction: column;
}

.detail-breadcrumb {
  font-size: 13px;
  color: var(--brand-700);
  margin-bottom: 8px;
}

.detail-breadcrumb a {
  color: var(--brand-600);
  text-decoration: none;
}

.detail-breadcrumb a:hover {
  text-decoration: underline;
}

.detail-brand-title {
  font-family: var(--font-heading);
  font-size: clamp(22px, 2.6vw, 28px);
  font-weight: 700;
  color: var(--text-strong);
  margin: 0 0 16px 0;
}

.detail-main-img-box {
  width: 100%;
  max-width: 520px;
  aspect-ratio: 16 / 10;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid var(--border);
  box-shadow: 0 8px 24px rgba(83, 54, 168, 0.08);
  background: var(--surface);
}

.detail-main-img-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Right Panel: Value Selection */
.detail-value-panel {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 8px 24px rgba(83, 54, 168, 0.06);
}

.panel-header-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4px;
}

.panel-title {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.panel-brand-circle {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 1.5px solid var(--brand-200);
  background: var(--brand-50);
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.panel-brand-circle img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.panel-subtext {
  font-size: 13px;
  color: var(--text-muted);
  margin: 0 0 16px 0;
}

.amount-chips-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin-bottom: 18px;
}

.amount-chip-btn {
  height: 44px;
  border: 1.5px solid var(--border);
  border-radius: 12px;
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  background: var(--white);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.15s ease;
  font-family: var(--font-body);
}

.amount-chip-btn:hover {
  border-color: var(--brand-400);
}

.amount-chip-btn.selected {
  border-color: var(--brand-600);
  background: var(--brand-50);
  color: var(--brand-700);
  font-weight: 700;
}

.amount-chip-check {
  font-size: 13px;
  font-weight: 700;
  color: var(--brand-600);
}

.selected-value-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 0;
  border-top: 1px solid var(--border);
  margin-bottom: 16px;
}

.selected-value-label {
  font-size: 14px;
  color: var(--text-body);
}

.selected-value-amount {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-strong);
}

.get-card-btn {
  width: 100%;
  height: 44px;
  font-size: 14px;
  font-weight: 700;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 14px rgba(83, 54, 168, 0.22);
  transition: opacity 0.2s ease;
}

.get-card-btn:hover {
  opacity: 0.94;
}

.panel-delivery-note {
  font-size: 12px;
  color: var(--text-muted);
  text-align: center;
  margin: 10px 0 0 0;
  line-height: 1.4;
}

/* ==========================================================================
   THE SHARED POPUP MODAL (Travel & Gift Card Variants)
   Max-width 480px, max-height 90vh, scrollable, Esc + click outside close,
   static labels above inputs (13px medium, 14px row gap),
   submit button "Request a Callback" (44px)
   ========================================================================== */

.shared-modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(29, 21, 51, 0.65);
  backdrop-filter: blur(4px);
  -webkit-backdrop-filter: blur(4px);
  z-index: 2200;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  box-sizing: border-box;
}

.shared-modal-dialog {
  background: #FFFFFF;
  border-radius: 16px;
  width: 100%;
  max-width: 480px;
  max-height: 90vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 50px rgba(43, 27, 84, 0.25);
  overflow: hidden;
  position: relative;
  box-sizing: border-box;
}

@media (max-width: 600px) {
  .shared-modal-backdrop {
    align-items: flex-end;
    padding: 0;
  }
  .shared-modal-dialog {
    border-radius: 20px 20px 0 0;
    max-height: 92vh;
    max-width: 100vw;
  }
}

.shared-modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
}

.shared-modal-title {
  font-family: var(--font-heading);
  font-size: 17px;
  font-weight: 700;
  color: var(--text-strong);
  margin: 0;
}

.shared-modal-close-btn {
  background: none;
  border: none;
  font-size: 24px;
  line-height: 1;
  color: var(--text-muted);
  cursor: pointer;
  padding: 4px;
  border-radius: 6px;
  transition: color 0.15s ease;
}

.shared-modal-close-btn:hover {
  color: var(--text-strong);
}

/* Modal Summary Block */
.modal-summary-block {
  margin: 14px 20px 0;
  padding: 10px 14px;
  background: var(--brand-50);
  border: 1px solid var(--brand-200);
  border-radius: 12px;
  display: flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}

.modal-summary-thumb {
  width: 60px;
  height: 40px;
  border-radius: 8px;
  overflow: hidden;
  flex-shrink: 0;
  background: var(--surface);
  border: 1px solid var(--border);
}

.modal-summary-thumb img,
.modal-summary-thumb svg {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.modal-summary-info {
  flex: 1;
  min-width: 0;
}

.modal-summary-heading {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 700;
  color: var(--text-strong);
  margin: 0 0 4px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.modal-summary-badge {
  display: inline-block;
  font-size: 12px;
  font-weight: 600;
  color: var(--brand-700);
}

/* Modal Form Body */
.shared-modal-body {
  overflow-y: auto;
  padding: 14px 20px 20px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.form-group-static {
  display: flex;
  flex-direction: column;
}

.static-field-label {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-strong);
  margin-bottom: 6px;
  display: block;
}

.static-field-input {
  width: 100%;
  height: 44px;
  padding: 0 14px;
  font-size: 14px;
  border: 1.5px solid var(--border);
  border-radius: 10px;
  background: #FFFFFF;
  color: var(--text-strong);
  font-family: var(--font-body);
  outline: none;
  box-sizing: border-box;
  transition: border-color 0.15s ease;
}

.static-field-input:focus {
  border-color: var(--brand-600);
}

.static-field-textarea {
  width: 100%;
  min-height: 68px;
  padding: 10px 14px;
  font-size: 14px;
  border: 1.5px solid var(--border);
  border-radius: 10px;
  background: #FFFFFF;
  color: var(--text-strong);
  font-family: var(--font-body);
  outline: none;
  resize: vertical;
  box-sizing: border-box;
  transition: border-color 0.15s ease;
}

.static-field-textarea:focus {
  border-color: var(--brand-600);
}

.form-2col-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

@media (max-width: 480px) {
  .form-2col-row {
    grid-template-columns: 1fr;
    gap: 14px;
  }
}

.phone-static-wrap {
  display: flex;
  border: 1.5px solid var(--border);
  border-radius: 10px;
  height: 44px;
  background: #FFFFFF;
  overflow: hidden;
  box-sizing: border-box;
}

.phone-static-wrap:focus-within {
  border-color: var(--brand-600);
}

.phone-prefix-static {
  padding: 0 12px;
  display: flex;
  align-items: center;
  background: var(--surface);
  color: var(--text-muted);
  font-size: 13px;
  font-weight: 600;
  border-right: 1px solid var(--border);
}

.phone-static-input {
  flex: 1;
  border: none;
  padding: 0 12px;
  font-size: 14px;
  font-family: var(--font-body);
  color: var(--text-strong);
  outline: none;
  height: 100%;
}

.stepper-control-box {
  display: flex;
  align-items: center;
  border: 1.5px solid var(--border);
  border-radius: 10px;
  height: 44px;
  overflow: hidden;
  background: #FFFFFF;
  width: 130px;
  box-sizing: border-box;
}

.stepper-btn-action {
  width: 38px;
  height: 100%;
  border: none;
  background: var(--surface);
  font-size: 16px;
  font-weight: 700;
  color: var(--brand-700);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background 0.15s ease;
}

.stepper-btn-action:hover {
  background: var(--brand-100);
}

.stepper-val-display {
  flex: 1;
  text-align: center;
  font-size: 14px;
  font-weight: 700;
  color: var(--text-strong);
}

.modal-checkbox-row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  cursor: pointer;
  font-size: 12px;
  color: var(--text-body);
  line-height: 1.45;
}

.modal-checkbox-row input {
  margin-top: 2px;
}

.modal-action-footer {
  display: flex;
  flex-direction: column;
  margin-top: 6px;
}

.modal-callback-btn {
  width: 100%;
  height: 44px;
  font-size: 14px;
  font-weight: 700;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  box-shadow: 0 4px 14px rgba(83, 54, 168, 0.22);
  transition: opacity 0.2s ease;
}

.modal-callback-btn:hover:not(:disabled) {
  opacity: 0.94;
}

.modal-callback-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.modal-under-note {
  font-size: 12px;
  color: var(--text-muted);
  text-align: center;
  margin-top: 8px;
}

/* Modal Error message */
.modal-field-error {
  font-size: 11px;
  color: var(--error);
  margin-top: 4px;
  font-weight: 500;
}

/* Modal Success View */
.modal-success-box {
  text-align: center;
  padding: 32px 20px;
}

.modal-success-icon {
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: #DCFCE7;
  color: #16A34A;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 26px;
  margin-bottom: 14px;
}

.modal-success-title {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 700;
  color: var(--text-strong);
  margin: 0 0 6px 0;
}

.modal-success-ref {
  font-size: 13px;
  color: var(--brand-700);
  font-weight: 600;
  margin-bottom: 6px;
}

.modal-success-msg {
  font-size: 13px;
  color: var(--text-body);
  margin: 0 0 20px 0;
}

.modal-success-close-btn {
  height: 40px;
  padding: 0 24px;
  border-radius: 999px;
  border: 1.5px solid var(--brand-600);
  background: #FFFFFF;
  color: var(--brand-600);
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
}

.modal-success-close-btn:hover {
  background: var(--brand-50);
}
`;

const updated = content.substring(0, idx) + newStyles;
fs.writeFileSync(cssPath, updated, 'utf8');
console.log('Successfully updated css/style.css! New total length:', updated.length);
