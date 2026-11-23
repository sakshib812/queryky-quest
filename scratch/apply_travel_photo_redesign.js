const fs = require('fs');
const path = require('path');

// 1. UPDATE CSS in css/style.css
const cssPath = 'css/style.css';
let css = fs.readFileSync(cssPath, 'utf8');

const oldGridMarker = '/* 2-Column Horizontal Packages Grid */';
const sGrid = css.indexOf(oldGridMarker);
const eGrid = css.indexOf('/* Travel Closing Strip */', sGrid);

if (sGrid !== -1 && eGrid !== -1) {
  const newTravelCardCss = `/* ==========================================================================
   COMPACT VERTICAL TRAVEL PACKAGES CARD (Reduced Width, Increased Height)
   ========================================================================== */
.travel-packages-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 260px));
  gap: 20px;
  justify-content: start;
}

@media (max-width: 1099px) {
  .travel-packages-grid {
    grid-template-columns: repeat(auto-fill, minmax(220px, 250px));
    gap: 16px;
  }
}

@media (max-width: 699px) {
  .travel-packages-grid {
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
  }
}

@media (max-width: 479px) {
  .travel-packages-grid {
    grid-template-columns: 1fr;
    max-width: 320px;
    margin: 0 auto;
  }
}

/* Compact Card: Height ~355px, Width ~250px */
.package-card-compact {
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 14px rgba(83, 54, 168, 0.05);
  display: flex;
  flex-direction: column;
  height: 355px;
  box-sizing: border-box;
  position: relative;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.2s ease;
}

@media (hover: hover) and (pointer: fine) {
  .package-card-compact:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(83, 54, 168, 0.12);
    border-color: var(--brand-200);
  }
}

/* Top Image Container (~160px height) */
.pkg-card-img-box {
  width: 100%;
  height: 160px;
  overflow: hidden;
  background: var(--surface);
  position: relative;
  border-radius: 15px 15px 0 0;
  flex-shrink: 0;
}

.pkg-photo-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
  transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
}

@media (hover: hover) and (pointer: fine) {
  .package-card-compact:hover .pkg-photo-img {
    transform: scale(1.05);
  }
}

/* SVG Fallback (for Bali Honeymoon) */
.pkg-svg-fallback {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, rgba(109, 79, 201, 0.08) 0%, rgba(248, 246, 255, 0.95) 100%);
  display: flex;
  align-items: center;
  justify-content: center;
}

.pkg-svg-fallback svg {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* Bottom Content Container */
.pkg-card-content {
  padding: 12px 14px 14px;
  display: flex;
  flex-direction: column;
  flex: 1;
  min-height: 0;
  box-sizing: border-box;
}

.pkg-eyebrow {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--brand-600);
  margin-bottom: 2px;
  line-height: 1;
}

.pkg-title {
  font-family: var(--font-heading);
  font-size: 15px;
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
  margin-bottom: 6px;
}

.pkg-desc {
  font-size: 12px;
  color: var(--text-muted);
  line-height: 1.35;
  margin: 0 0 10px 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  text-overflow: ellipsis;
  flex: 1;
}

/* Professional & Friendly Text-Only Button (No arrow icon) */
.pkg-enquire-btn-clean {
  width: 100%;
  height: 36px;
  padding: 0 16px;
  font-size: 13.5px;
  font-weight: 600;
  letter-spacing: 0.01em;
  background: var(--brand-gradient);
  color: #FFFFFF !important;
  border: none;
  border-radius: 999px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  text-decoration: none;
  box-shadow: 0 2px 8px rgba(109, 79, 201, 0.2);
  transition: opacity 0.2s ease, transform 0.15s ease, box-shadow 0.2s ease;
  margin-top: auto;
}

.pkg-enquire-btn-clean:hover {
  opacity: 0.94;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(109, 79, 201, 0.28);
}

`;
  css = css.slice(0, sGrid) + newTravelCardCss + css.slice(eGrid);
  fs.writeFileSync(cssPath, css, 'utf8');
  console.log('Updated travel card styles in css/style.css');
} else {
  console.warn('Could not find travel grid markers in css/style.css');
}

// 2. UPDATE views/travel.html
const travelHtmlPath = 'views/travel.html';
let travelHtml = fs.readFileSync(travelHtmlPath, 'utf8');

const oldCardsGridRegex = /<div class="travel-packages-grid tab-enter-active"[\s\S]*?<\/article>\s*<\/div>/;
const newCardsGrid = `<div class="travel-packages-grid tab-enter-active" key="activeTab">
        <article
          ng-repeat="pkg in visiblePackages track by pkg.id"
          class="package-card-compact"
          aria-label="{{pkg.title}}"
        >
          <!-- Top Photo Image (~160px height, object-fit: cover) -->
          <div class="pkg-card-img-box">
            <img
              ng-if="pkg.image"
              ng-src="{{pkg.image}}"
              class="pkg-photo-img"
              alt="{{pkg.alt || pkg.title}}"
              loading="lazy"
              decoding="async"
            />
            <!-- Bali Honeymoon Fallback Illustration -->
            <div
              ng-if="!pkg.image"
              class="pkg-svg-fallback"
              ng-bind-html="pkg.trustedSvg"
              role="img"
              aria-label="{{pkg.title}} illustration"
            ></div>
          </div>

          <!-- Bottom Content Box -->
          <div class="pkg-card-content">
            <span class="pkg-eyebrow">{{pkg.destination}}</span>
            <h3 class="pkg-title" title="{{pkg.title}}">{{pkg.title}}</h3>
            <span class="pkg-duration-pill">{{pkg.duration}}</span>
            <p class="pkg-desc" title="{{pkg.description}}">{{pkg.description}}</p>

            <!-- Professional Text-Only Button (Friendly & Clean) -->
            <button
              type="button"
              class="pkg-enquire-btn-clean"
              ng-click="openEnquiryModal(pkg, $event)"
              aria-label="Enquire about {{pkg.title}}"
            >
              Enquire Now
            </button>
          </div>
        </article>
      </div>`;

if (oldCardsGridRegex.test(travelHtml)) {
  travelHtml = travelHtml.replace(oldCardsGridRegex, newCardsGrid);
  fs.writeFileSync(travelHtmlPath, travelHtml, 'utf8');
  console.log('Updated package card markup in views/travel.html');
} else {
  console.warn('oldCardsGridRegex did not match in views/travel.html');
}

// 3. UPDATE views/home.html travel teaser
const homeHtmlPath = 'views/home.html';
let homeHtml = fs.readFileSync(homeHtmlPath, 'utf8');

const oldHomeTeaserRegex = /<!-- 4 Featured Packages Grid[\s\S]*?<\/article>\s*<\/div>/;
const newHomeTeaser = `<!-- 4 Featured Packages Grid (Compact Vertical Cards with Photos) -->
    <div class="travel-packages-grid">
      <article
        ng-repeat="pkg in teaserPackages"
        class="package-card-compact"
        aria-label="{{pkg.title}}"
      >
        <div class="pkg-card-img-box">
          <img
            ng-if="pkg.image"
            ng-src="{{pkg.image}}"
            class="pkg-photo-img"
            alt="{{pkg.alt || pkg.title}}"
            loading="lazy"
            decoding="async"
          />
          <div
            ng-if="!pkg.image"
            class="pkg-svg-fallback"
            ng-bind-html="pkg.trustedSvg"
            role="img"
            aria-label="{{pkg.title}} illustration"
          ></div>
        </div>
        <div class="pkg-card-content">
          <span class="pkg-eyebrow">{{pkg.destination}}</span>
          <h3 class="pkg-title" title="{{pkg.title}}">{{pkg.title}}</h3>
          <span class="pkg-duration-pill">{{pkg.duration}}</span>
          <p class="pkg-desc" title="{{pkg.description}}">{{pkg.description}}</p>
          <button
            type="button"
            class="pkg-enquire-btn-clean"
            ng-click="openEnquiryModal(pkg, $event)"
            aria-label="Enquire about {{pkg.title}}"
          >
            Enquire Now
          </button>
        </div>
      </article>
    </div>`;

if (oldHomeTeaserRegex.test(homeHtml)) {
  homeHtml = homeHtml.replace(oldHomeTeaserRegex, newHomeTeaser);
  fs.writeFileSync(homeHtmlPath, homeHtml, 'utf8');
  console.log('Updated travel teaser in views/home.html');
} else {
  console.warn('oldHomeTeaserRegex did not match in views/home.html');
}

// 4. UPDATE js/app.js: ensure openTravelModal handles pkg.image
const appJsPath = 'js/app.js';
let appJs = fs.readFileSync(appJsPath, 'utf8');

const oldModalData = `alt: pkg ? (pkg.alt || pkg.title) : 'Holiday package',
        trustedSvg: trustedSvg
      };`;

const newModalData = `alt: pkg ? (pkg.alt || pkg.title) : 'Holiday package',
        image: pkg ? pkg.image : null,
        trustedSvg: trustedSvg
      };`;

if (appJs.includes(oldModalData)) {
  appJs = appJs.replace(oldModalData, newModalData);
  fs.writeFileSync(appJsPath, appJs, 'utf8');
  console.log('Updated openTravelModal modalData in js/app.js');
}

// 5. UPDATE index.html: inlined templates and modal thumbnail
let indexHtml = fs.readFileSync('index.html', 'utf8');

// Update modal summary strip in index.html to handle photo or svg
const oldTravelThumb = `<div class="modal-summary-strip" ng-if="modalVariant === 'travel' && modalData.title">
        <div class="modal-summary-thumb-box" ng-bind-html="modalData.trustedSvg" aria-label="{{modalData.alt}}" role="img"></div>`;

const newTravelThumb = `<div class="modal-summary-strip" ng-if="modalVariant === 'travel' && modalData.title">
        <div class="modal-summary-thumb-box">
          <img ng-if="modalData.image" ng-src="{{modalData.image}}" alt="{{modalData.alt}}" style="width: 100%; height: 100%; object-fit: cover;" />
          <div ng-if="!modalData.image" ng-bind-html="modalData.trustedSvg" aria-label="{{modalData.alt}}" role="img" style="width: 100%; height: 100%;"></div>
        </div>`;

if (indexHtml.includes(oldTravelThumb)) {
  indexHtml = indexHtml.replace(oldTravelThumb, newTravelThumb);
  console.log('Updated travel thumbnail in index.html modal');
}

// Sync views/travel.html and views/home.html into index.html
function syncTemplate(id, filePath) {
  const fileContent = fs.readFileSync(filePath, 'utf8');
  const startTag = `<script type="text/ng-template" id="${id}">`;
  const s = indexHtml.indexOf(startTag);
  if (s !== -1) {
    const e = indexHtml.indexOf('</script>', s);
    indexHtml = indexHtml.slice(0, s) + startTag + '\n' + fileContent + '\n  ' + indexHtml.slice(e);
    console.log(`Synced ${id} into index.html`);
  }
}

syncTemplate('views/travel.html', 'views/travel.html');
syncTemplate('views/home.html', 'views/home.html');

fs.writeFileSync('index.html', indexHtml, 'utf8');
console.log('All updates applied successfully!');

