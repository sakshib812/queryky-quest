const fs = require('fs');

const cssPath = 'css/style.css';
let css = fs.readFileSync(cssPath, 'utf8');

const targetIdx = css.indexOf('/* Stats Numbers max 32px */');
if (targetIdx === -1) {
  console.error('Target string not found in css/style.css');
  process.exit(1);
}

const newCss = `/* Stats Numbers max 32px */
.stat-number,
.stat-value {
  font-size: clamp(22px, 2.5vw, 32px) !important;
}

/* Home Services Cards: Stat Labels 11px & Stat Values Max 20px (Problem 5 Fix) */
.service-stat-col {
  min-width: 0 !important;
  flex: 1 !important;
}

.service-stat-label {
  font-size: 11px !important;
  font-weight: 600 !important;
  letter-spacing: 0.05em !important;
  text-transform: uppercase !important;
  color: var(--text-muted) !important;
  display: block !important;
  margin-bottom: 2px !important;
  white-space: nowrap !important;
  overflow: hidden !important;
  text-overflow: ellipsis !important;
}

.service-stat-value {
  font-size: clamp(13px, 1.1vw, 20px) !important;
  font-weight: 600 !important;
  color: var(--text-strong) !important;
  display: block !important;
  line-height: 1.25 !important;
  overflow-wrap: anywhere !important;
  word-break: break-word !important;
  white-space: normal !important;
}

/* Top Padding Under Floating Header for All Hero/Banner Blocks (Problem 1 Fix) */
.compact-page-banner,
.giftcard-detail-page,
.contact-hero,
.policies-banner {
  padding-top: calc(var(--header-height, 58px) + 24px) !important;
}

/* ==========================================================================
   SHARED CATEGORY TABS COMPONENT (Travel & Gift Cards)
   ========================================================================== */
.category-tabs-container {
  max-width: var(--max-width, 1120px);
  margin: 24px auto 32px;
  padding: 0 20px;
  box-sizing: border-box;
}

.category-tabs-scroll-wrap {
  position: relative;
  overflow-x: auto;
  overflow-y: hidden;
  scrollbar-width: none;
  -ms-overflow-style: none;
  scroll-snap-type: x mandatory;
  -webkit-overflow-scrolling: touch;
  padding: 4px 2px;
}

.category-tabs-scroll-wrap::-webkit-scrollbar {
  display: none;
}

.category-tabs-row {
  display: flex;
  align-items: center;
  gap: 8px;
  width: max-content;
  position: relative;
}

.category-tab-btn {
  height: 40px;
  padding: 0 16px;
  font-size: 14px;
  font-weight: 500;
  border-radius: 999px;
  border: 1px solid var(--border);
  background: #FFFFFF;
  color: var(--text-body);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  white-space: nowrap;
  scroll-snap-align: start;
  font-family: var(--font-body);
  outline: none;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
}

.category-tab-btn:hover {
  background: var(--brand-50);
  color: var(--brand-700);
  border-color: var(--brand-200);
}

.category-tab-btn:focus-visible {
  outline: 2px solid var(--brand-600);
  outline-offset: 2px;
}

.category-tab-btn.active {
  background: var(--brand-gradient) !important;
  color: #FFFFFF !important;
  border-color: transparent !important;
  font-weight: 600;
  box-shadow: 0 4px 14px rgba(109, 79, 201, 0.28) !important;
}

.tab-count-badge {
  font-size: 12px;
  font-weight: 600;
  padding: 1px 7px;
  border-radius: 999px;
  background: rgba(109, 79, 201, 0.09);
  color: var(--brand-700);
  transition: background 0.2s ease, color 0.2s ease;
}

.category-tab-btn.active .tab-count-badge {
  background: rgba(255, 255, 255, 0.28) !important;
  color: #FFFFFF !important;
}

/* Tab Swap Transition Area (Min-Height Preserves Page Flow) */
.tab-swap-container {
  min-height: 420px;
  position: relative;
}

.tab-enter-active {
  animation: tabSwapFadeUp 0.35s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes tabSwapFadeUp {
  0% {
    opacity: 0;
    transform: translateY(12px) scale(0.99);
  }
  100% {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

/* ==========================================================================
   TRAVEL PACKAGES PAGE (/travel)
   Fixed Size Horizontal Card (548px x 176px on Desktop)
   ========================================================================== */
.travel-page-container {
  max-width: var(--max-width, 1120px);
  margin: 0 auto;
  padding: 0 20px 60px;
  box-sizing: border-box;
}

/* Compact Banner (~140px) */
.compact-page-banner {
  background: linear-gradient(135deg, #F8F6FF 0%, #EFEAFD 100%);
  border-bottom: 1px solid var(--border);
  padding: calc(var(--header-height, 58px) + 24px) 20px 24px;
  text-align: center;
}

.compact-banner-breadcrumb {
  font-size: 12.5px;
  color: var(--brand-700);
  margin-bottom: 6px;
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

/* Destination Header (Shown only in Destination Tabs) */
.destination-tab-heading {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 20px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--border);
}

.dest-heading-title {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.dest-heading-tagline {
  font-size: 13px;
  color: var(--text-muted);
  margin: 0;
}

/* 2-Column Horizontal Packages Grid */
.travel-packages-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 24px;
}

@media (max-width: 699px) {
  .travel-packages-grid {
    grid-template-columns: 1fr;
    gap: 16px;
  }
}

/* Fixed Size Horizontal Package Card (~548px x 176px) */
.package-card-horizontal {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 16px rgba(83, 54, 168, 0.05);
  display: grid;
  grid-template-columns: 38% 1fr;
  height: 176px;
  box-sizing: border-box;
  position: relative;
  transition: transform 0.25s ease, box-shadow 0.25s ease;
}

@media (max-width: 699px) {
  .package-card-horizontal {
    grid-template-columns: 1fr;
    height: auto;
  }
}

.package-card-horizontal::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: var(--brand-gradient);
  opacity: 0;
  transition: opacity 0.25s ease;
  z-index: 5;
}

@media (hover: hover) and (pointer: fine) {
  .package-card-horizontal:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(83, 54, 168, 0.12);
  }
  .package-card-horizontal:hover::before {
    opacity: 1;
  }
}

/* Left SVG Illustration Container (38% on Desktop) */
.pkg-horizontal-img-box {
  width: 100%;
  height: 100%;
  overflow: hidden;
  background: var(--surface);
  position: relative;
  border-radius: 16px 0 0 16px;
}

@media (max-width: 699px) {
  .pkg-horizontal-img-box {
    aspect-ratio: 16 / 9;
    height: 160px;
    border-radius: 16px 16px 0 0;
  }
}

.pkg-horizontal-img-box svg,
.pkg-horizontal-img-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.35s ease;
}

@media (hover: hover) and (pointer: fine) {
  .package-card-horizontal:hover .pkg-horizontal-img-box svg,
  .package-card-horizontal:hover .pkg-horizontal-img-box img {
    transform: scale(1.05);
  }
}

/* Right Content Column */
.pkg-horizontal-content {
  padding: 14px 16px 14px 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-width: 0;
  box-sizing: border-box;
}

.pkg-eyebrow {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: var(--brand-600);
  margin-bottom: 2px;
  line-height: 1;
}

.pkg-title {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 4px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  line-height: 1.25;
}

.pkg-duration-pill {
  font-size: 11px;
  font-weight: 600;
  color: var(--brand-800);
  background: var(--brand-100);
  padding: 1px 8px;
  border-radius: 999px;
  display: inline-block;
  width: fit-content;
  margin-bottom: 4px;
}

.pkg-desc {
  font-size: 12.5px;
  color: var(--text-muted);
  line-height: 1.35;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  text-overflow: ellipsis;
}

.pkg-enquire-btn {
  height: 38px;
  padding: 0 16px;
  font-size: 13.5px;
  font-weight: 600;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  width: fit-content;
  margin-top: auto;
  box-shadow: 0 2px 8px rgba(109, 79, 201, 0.2);
  transition: opacity 0.2s ease, box-shadow 0.2s ease;
  text-decoration: none;
}

.pkg-enquire-btn .btn-arrow-icon {
  transition: transform 0.2s ease;
  display: inline-block;
}

@media (hover: hover) and (pointer: fine) {
  .package-card-horizontal:hover .pkg-enquire-btn .btn-arrow-icon,
  .pkg-enquire-btn:hover .btn-arrow-icon {
    transform: translateX(4px);
  }
  .pkg-enquire-btn:hover {
    opacity: 0.93;
  }
}

/* Travel Closing Strip */
.travel-closing-strip {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  margin-top: 36px;
  box-sizing: border-box;
}

.travel-closing-text {
  font-size: 14px;
  color: var(--text-strong);
  font-weight: 500;
  margin: 0;
}

.travel-closing-btn {
  height: 40px;
  padding: 0 20px;
  font-size: 14px;
  font-weight: 600;
  border-radius: 999px;
  border: 1px solid var(--brand-300);
  background: #FFFFFF;
  color: var(--brand-700);
  cursor: pointer;
  transition: all 0.2s ease;
}

.travel-closing-btn:hover {
  background: var(--brand-50);
  border-color: var(--brand-600);
}

/* ==========================================================================
   REUSABLE GiftCardImage COMPONENT (Section 4)
   Fixed 16:10 Frame, Never Cropped or Distorted
   ========================================================================== */
.giftcard-image-frame {
  width: 100%;
  aspect-ratio: 16 / 10;
  border-radius: 14px;
  overflow: hidden;
  position: relative;
  background: linear-gradient(135deg, rgba(109, 79, 201, 0.08) 0%, rgba(248, 246, 255, 0.95) 100%);
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
  box-sizing: border-box;
}

/* Mode 1: Within +/-8% of 1.6 -> Cover (Zomato, IKEA) */
.giftcard-img-cover {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

/* Mode 2: Non-16:10 -> Contain on Blurred Backdrop (Flipkart, Amazon, Swiggy, etc.) */
.giftcard-blur-backdrop {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: blur(24px) saturate(1.2);
  transform: scale(1.25);
  opacity: 0.6;
  z-index: 1;
  pointer-events: none;
}

.giftcard-img-contain {
  position: relative;
  z-index: 2;
  width: auto;
  height: auto;
  max-width: 88%;
  max-height: 88%;
  object-fit: contain;
  margin: auto;
  display: block;
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.08));
}

/* Mode 3: Neutral Lavender Placeholder (Blinkit) */
.giftcard-placeholder-box {
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #F3EFFE 0%, #E4DBFC 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 12px;
  text-align: center;
  box-sizing: border-box;
}

.gc-placeholder-brand {
  font-family: var(--font-heading);
  font-size: 15px;
  font-weight: 700;
  color: var(--brand-800);
  letter-spacing: -0.01em;
}

.gc-placeholder-tag {
  font-size: 11px;
  color: var(--brand-600);
  margin-top: 3px;
  font-weight: 500;
}

/* Diagonal Shine Sweep Animation on Hover */
.giftcard-image-frame::after {
  content: '';
  position: absolute;
  top: -50%;
  left: -60%;
  width: 40%;
  height: 200%;
  background: linear-gradient(
    90deg,
    rgba(255, 255, 255, 0) 0%,
    rgba(255, 255, 255, 0.45) 50%,
    rgba(255, 255, 255, 0) 100%
  );
  transform: rotate(25deg);
  pointer-events: none;
  z-index: 3;
  opacity: 0;
  transition: opacity 0.15s ease;
}

@media (hover: hover) and (pointer: fine) {
  .giftcard-tile:hover .giftcard-image-frame::after {
    opacity: 1;
    animation: shineSweep 0.5s ease-out forwards;
  }
}

@keyframes shineSweep {
  0% {
    left: -60%;
  }
  100% {
    left: 140%;
  }
}

/* ==========================================================================
   GIFT CARDS PAGE (/gift-cards)
   Responsive 5/4/3/2 Grid, Identical Tiles
   ========================================================================== */
.giftcards-page-container {
  max-width: var(--max-width, 1120px);
  margin: 0 auto;
  padding: 0 20px 60px;
  box-sizing: border-box;
}

/* Category Heading in Category Tabs */
.category-tab-heading {
  display: flex;
  align-items: baseline;
  gap: 10px;
  margin-bottom: 20px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--border);
}

.cat-heading-title {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.cat-heading-count {
  font-size: 13px;
  color: var(--text-muted);
}

/* Responsive Tiles Grid: 5 cols (>=1200px), 4 (>=992px), 3 (>=700px), 2 below */
.giftcards-responsive-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 20px;
}

@media (max-width: 1199px) {
  .giftcards-responsive-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

@media (max-width: 991px) {
  .giftcards-responsive-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

@media (max-width: 699px) {
  .giftcards-responsive-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 14px;
  }
}

/* Brand Card Tile */
.giftcard-tile {
  display: flex;
  flex-direction: column;
  text-decoration: none;
  cursor: pointer;
  border-radius: 14px;
  outline: none;
  transition: transform 0.25s ease;
}

.giftcard-tile:focus-visible {
  outline: 2px solid var(--brand-600);
  outline-offset: 4px;
}

@media (hover: hover) and (pointer: fine) {
  .giftcard-tile:hover {
    transform: translateY(-4px);
  }
  .giftcard-tile:hover .giftcard-image-frame {
    box-shadow: 0 10px 24px rgba(83, 54, 168, 0.14);
  }
}

.giftcard-tile-info {
  padding-top: 8px;
  display: flex;
  flex-direction: column;
}

.giftcard-tile-name {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  line-height: 1.3;
}

.giftcard-tile-cat {
  font-size: 12px;
  color: var(--text-muted);
  margin-top: 2px;
}

/* Extra Dashed Tile (Only in Category Tabs) */
.giftcard-dashed-tile {
  border: 1.5px dashed var(--brand-300);
  border-radius: 14px;
  background: rgba(248, 246, 255, 0.6);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 16px;
  box-sizing: border-box;
  aspect-ratio: 16 / 10;
  cursor: pointer;
  transition: border-color 0.2s ease, background-color 0.2s ease, transform 0.2s ease;
}

.giftcard-dashed-tile:hover {
  border-color: var(--brand-600);
  background: var(--brand-50);
  transform: translateY(-3px);
}

.dashed-tile-title {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-strong);
  margin-bottom: 8px;
}

.dashed-tile-btn {
  height: 32px;
  padding: 0 14px;
  font-size: 12px;
  font-weight: 600;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  box-shadow: 0 2px 6px rgba(109, 79, 201, 0.2);
}

/* ==========================================================================
   GIFT CARD DETAIL PAGE (/gift-cards/:slug)
   Balanced Centered 2-Column Layout (Max 1120px)
   ========================================================================== */
.giftcard-detail-page {
  padding-top: calc(var(--header-height, 58px) + 24px) !important;
  padding-bottom: 60px;
}

.giftcard-detail-container {
  max-width: var(--max-width, 1120px);
  margin: 0 auto;
  padding: 0 20px;
  box-sizing: border-box;
}

.detail-header-block {
  margin-bottom: 24px;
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
  font-size: clamp(24px, 2.6vw, 28px);
  font-weight: 700;
  color: var(--text-strong);
  margin: 0;
}

/* 2-Column Layout on Desktop: Left Max 600px, Right 380px, 40px Gap */
.giftcard-detail-columns {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 380px;
  gap: 40px;
  align-items: start;
}

@media (max-width: 991px) {
  .giftcard-detail-columns {
    grid-template-columns: 1fr;
    gap: 32px;
  }
}

/* Left Hero Image with 3deg Tilt on Hover */
.detail-image-box {
  width: 100%;
  max-width: 600px;
  aspect-ratio: 16 / 10;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 8px 24px rgba(83, 54, 168, 0.08);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
  transform-origin: center center;
}

@media (hover: hover) and (pointer: fine) {
  .detail-image-box:hover {
    transform: perspective(1000px) rotateX(1.5deg) rotateY(-2deg) scale(1.01);
    box-shadow: 0 16px 36px rgba(83, 54, 168, 0.14);
  }
}

/* Right Sticky Value Panel */
.detail-value-panel {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 20px;
  box-shadow: 0 8px 24px rgba(83, 54, 168, 0.06);
  box-sizing: border-box;
}

@media (min-width: 992px) {
  .detail-value-panel {
    position: sticky;
    top: calc(var(--header-height, 58px) + 16px);
  }
}

.panel-heading-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 4px;
}

.panel-title {
  font-family: var(--font-heading);
  font-size: 17px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.panel-avatar-circle {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 1px solid var(--border);
  background: #FFFFFF;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.panel-avatar-circle img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  padding: 4px;
  box-sizing: border-box;
}

.panel-subtext {
  font-size: 13px;
  color: var(--text-muted);
  margin: 0 0 16px 0;
}

/* 2x2 Amount Chips Grid (44px High) */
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
  font-weight: 500;
  color: var(--text-strong);
  background: #FFFFFF;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  transition: all 0.15s ease;
  font-family: var(--font-body);
  outline: none;
}

.amount-chip-btn:hover {
  border-color: var(--brand-300);
  background: var(--brand-50);
}

.amount-chip-btn:focus-visible {
  outline: 2px solid var(--brand-600);
  outline-offset: 2px;
}

.amount-chip-btn.selected {
  border-color: var(--brand-600) !important;
  background: var(--brand-50) !important;
  color: var(--brand-700) !important;
  font-weight: 700;
  box-shadow: 0 2px 8px rgba(109, 79, 201, 0.15);
}

.chip-check-icon {
  font-size: 13px;
  font-weight: 700;
  color: var(--brand-600);
  animation: checkPopIn 0.15s cubic-bezier(0.16, 1, 0.3, 1) forwards;
}

@keyframes checkPopIn {
  from {
    opacity: 0;
    transform: scale(0.6);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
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
  font-size: 13.5px;
  color: var(--text-body);
}

.selected-value-amount {
  font-size: 18px;
  font-weight: 700;
  color: var(--text-strong);
  transition: opacity 0.15s ease;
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
  gap: 6px;
  box-shadow: 0 4px 14px rgba(83, 54, 168, 0.22);
  transition: opacity 0.2s ease;
  text-decoration: none;
}

.get-card-btn .btn-arrow-icon {
  transition: transform 0.2s ease;
  display: inline-block;
}

.get-card-btn:hover {
  opacity: 0.94;
}

.get-card-btn:hover .btn-arrow-icon {
  transform: translateX(4px);
}

.panel-delivery-note {
  font-size: 12px;
  color: var(--text-muted);
  text-align: center;
  margin: 10px 0 0 0;
  line-height: 1.4;
}

/* Bottom Sections: How It Works & More in Category */
.detail-bottom-sections {
  margin-top: 48px;
  padding-top: 36px;
  border-top: 1px solid var(--border);
}

.how-it-works-block {
  margin-bottom: 48px;
}

.section-subheading {
  font-family: var(--font-heading);
  font-size: 20px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 20px 0;
}

.how-it-works-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

@media (max-width: 699px) {
  .how-it-works-grid {
    grid-template-columns: 1fr;
    gap: 14px;
  }
}

.how-step-card {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 18px;
  box-shadow: 0 2px 10px rgba(83, 54, 168, 0.04);
}

.how-step-icon-wrap {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: var(--brand-50);
  border: 1px solid var(--brand-100);
  color: var(--brand-600);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 12px;
}

.how-step-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 4px 0;
}

.how-step-desc {
  font-size: 13px;
  color: var(--text-muted);
  line-height: 1.4;
  margin: 0;
}

/* ==========================================================================
   ENQUIRY POPUP MODAL: MUCH SMALLER (Section 6)
   Width 400px, 20px Padding, Fits in 720px Height Without Scrollbar
   ========================================================================== */
.shared-modal-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(22, 11, 46, 0.55);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  z-index: 10000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
  box-sizing: border-box;
  animation: modalBackdropFadeIn 0.2s ease-out;
}

@keyframes modalBackdropFadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.shared-modal-dialog {
  background: #FFFFFF;
  border-radius: 18px;
  width: 100%;
  max-width: 400px;
  box-shadow: 0 20px 50px rgba(43, 27, 84, 0.25);
  position: relative;
  box-sizing: border-box;
  animation: modalScaleIn 0.2s cubic-bezier(0.16, 1, 0.3, 1);
  overflow: hidden;
}

@keyframes modalScaleIn {
  from {
    opacity: 0;
    transform: scale(0.96);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@media (max-width: 599px) {
  .shared-modal-backdrop {
    align-items: flex-end;
    padding: 0;
  }
  .shared-modal-dialog {
    border-radius: 20px 20px 0 0;
    max-height: 92vh;
    max-width: 100vw;
    overflow-y: auto;
  }
}

.shared-modal-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px 12px;
  flex-shrink: 0;
}

.shared-modal-title {
  font-family: var(--font-heading);
  font-size: 16px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0;
}

.shared-modal-close-btn {
  width: 32px;
  height: 32px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 50%;
  color: var(--text-muted);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  line-height: 1;
  transition: all 0.15s ease;
  padding: 0;
}

.shared-modal-close-btn:hover {
  background: var(--brand-50);
  color: var(--brand-700);
  border-color: var(--brand-200);
}

/* 56px High Summary Strip */
.modal-summary-strip {
  margin: 0 20px 14px;
  padding: 6px 12px;
  background: var(--brand-50);
  border: 1px solid var(--brand-100);
  border-radius: 12px;
  height: 56px;
  display: flex;
  align-items: center;
  gap: 12px;
  box-sizing: border-box;
}

.modal-summary-thumb-box {
  width: 44px;
  height: 44px;
  border-radius: 8px;
  overflow: hidden;
  flex-shrink: 0;
  background: #FFFFFF;
  border: 1px solid var(--border);
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-summary-thumb-box img,
.modal-summary-thumb-box svg {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.modal-summary-text {
  flex: 1;
  min-width: 0;
}

.modal-summary-name {
  font-family: var(--font-heading);
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  margin: 0 0 2px 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  line-height: 1.25;
}

.modal-summary-sub {
  font-size: 12px;
  color: var(--text-muted);
  margin: 0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

/* Modal Form Container */
.shared-modal-body {
  padding: 0 20px 20px;
  box-sizing: border-box;
}

.modal-fields-stack {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.form-group-static {
  display: flex;
  flex-direction: column;
}

.form-2col-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.static-field-label {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-strong);
  margin-bottom: 4px;
  display: block;
  line-height: 1;
}

.static-field-input {
  width: 100%;
  height: 40px;
  padding: 0 12px;
  font-size: 14px;
  border: 1px solid var(--border);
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

.phone-static-wrap {
  display: flex;
  height: 40px;
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
  background: #FFFFFF;
}

.phone-static-wrap:focus-within {
  border-color: var(--brand-600);
}

.phone-prefix-static {
  background: var(--surface);
  color: var(--text-muted);
  padding: 0 10px;
  display: flex;
  align-items: center;
  font-size: 13px;
  font-weight: 600;
  border-right: 1px solid var(--border);
}

.phone-static-input {
  flex: 1;
  height: 100%;
  border: none;
  outline: none;
  padding: 0 12px;
  font-size: 14px;
  font-family: var(--font-body);
  color: var(--text-strong);
}

/* Stepper Control (34px High) */
.stepper-control-box {
  display: flex;
  align-items: center;
  border: 1px solid var(--border);
  border-radius: 10px;
  height: 40px;
  background: #FFFFFF;
  overflow: hidden;
}

.stepper-btn-action {
  width: 36px;
  height: 100%;
  background: var(--surface);
  border: none;
  font-size: 16px;
  font-weight: 600;
  color: var(--text-strong);
  cursor: pointer;
  transition: background 0.15s ease;
}

.stepper-btn-action:hover {
  background: var(--brand-100);
}

.stepper-val-display {
  flex: 1;
  text-align: center;
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
}

/* Collapsible Note Toggle Link */
.modal-note-toggle-btn {
  background: none;
  border: none;
  font-size: 12px;
  color: var(--brand-600);
  cursor: pointer;
  padding: 2px 0;
  text-align: left;
  font-weight: 500;
  text-decoration: underline;
  width: fit-content;
}

.modal-note-toggle-btn:hover {
  color: var(--brand-800);
}

.static-field-textarea {
  width: 100%;
  height: 60px;
  padding: 8px 12px;
  font-size: 13px;
  border: 1px solid var(--border);
  border-radius: 10px;
  background: #FFFFFF;
  color: var(--text-strong);
  font-family: var(--font-body);
  outline: none;
  resize: none;
  box-sizing: border-box;
  margin-top: 4px;
}

.static-field-textarea:focus {
  border-color: var(--brand-600);
}

/* Consent Checkbox */
.modal-checkbox-row {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 12px;
  color: var(--text-body);
  cursor: pointer;
  line-height: 1.35;
}

.modal-checkbox-row input[type="checkbox"] {
  accent-color: var(--brand-600);
  margin-top: 2px;
  width: 15px;
  height: 15px;
  cursor: pointer;
}

.modal-field-error {
  font-size: 11px;
  color: #BE123C;
  margin-top: 2px;
  display: block;
}

/* Submit Action Button (42px) */
.modal-callback-btn {
  width: 100%;
  height: 42px;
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
  box-shadow: 0 4px 12px rgba(109, 79, 201, 0.22);
  transition: opacity 0.2s ease;
  margin-top: 4px;
}

.modal-callback-btn:hover {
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
  margin: 6px 0 0 0;
}

/* Success State Box */
.modal-success-box {
  padding: 32px 20px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.modal-success-icon {
  width: 52px;
  height: 52px;
  border-radius: 50%;
  background: #ECFDF5;
  border: 1.5px solid #A7F3D0;
  color: #059669;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 14px;
  animation: checkPopIn 0.25s ease-out;
}

.modal-success-title {
  font-family: var(--font-heading);
  font-size: 18px;
  font-weight: 700;
  color: var(--text-strong);
  margin: 0 0 6px 0;
}

.modal-success-ref {
  font-size: 13px;
  color: var(--text-muted);
  margin: 0 0 4px 0;
}

.modal-success-msg {
  font-size: 13.5px;
  color: var(--text-body);
  margin: 0 0 20px 0;
}

.modal-success-close-btn {
  height: 38px;
  padding: 0 24px;
  font-size: 13px;
  font-weight: 600;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 999px;
  cursor: pointer;
  color: var(--text-strong);
  transition: all 0.15s ease;
}

.modal-success-close-btn:hover {
  background: var(--brand-50);
  border-color: var(--brand-300);
}

/* Prefers-reduced-motion Overrides (Section 8) */
@media (prefers-reduced-motion: reduce) {
  .package-card-horizontal,
  .package-card-horizontal:hover,
  .pkg-horizontal-img-box svg,
  .pkg-horizontal-img-box img,
  .pkg-enquire-btn .btn-arrow-icon,
  .giftcard-tile,
  .giftcard-tile:hover,
  .detail-image-box,
  .detail-image-box:hover,
  .get-card-btn .btn-arrow-icon,
  .category-tab-btn,
  .tab-enter-active,
  .shared-modal-dialog,
  .chip-check-icon,
  .modal-success-icon {
    animation: none !important;
    transition: none !important;
    transform: none !important;
  }
  .giftcard-image-frame::after {
    display: none !important;
  }
}
`;

const resultCss = css.slice(0, targetIdx) + newCss;
fs.writeFileSync(cssPath, resultCss, 'utf8');
console.log('Successfully wrote updated redesign CSS to css/style.css');
