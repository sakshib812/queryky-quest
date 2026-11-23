css_rules = '''

/* =============================================================================
   HERO VISUAL & BOTTOM CONTACT SECTION STYLES
   ============================================================================= */

/* 1. Hero Grid Adjustment for HeroVisual */
.hero-section {
  min-height: 600px;
}

@media (min-width: 992px) {
  .hero-grid {
    grid-template-columns: 55% 45%;
    gap: 40px;
    align-items: center;
    min-height: 520px;
  }
  .hero-visual-col {
    display: flex;
    justify-content: flex-end;
    align-items: center;
    position: relative;
    z-index: 2;
  }
}

@media (max-width: 991px) {
  .hero-grid {
    grid-template-columns: 1fr;
    gap: 32px;
  }
  .hero-visual-col {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    z-index: 2;
  }
}

/* Video overlay contrast optimization */
.hero-video-overlay {
  background: rgba(246, 244, 252, 0.65) !important;
}

/* 2. HeroVisual Container */
.hero-visual-wrap {
  position: relative;
  width: 100%;
  max-width: 480px;
  aspect-ratio: 1 / 1;
  display: flex;
  align-items: center;
  justify-content: center;
  user-select: none;
  background: transparent;
}

@media (max-width: 991px) {
  .hero-visual-wrap {
    max-width: 340px;
    margin: 0 auto;
  }
}

.hero-visual-svg {
  width: 100%;
  height: 100%;
  overflow: visible;
  display: block;
}

/* 3. HeroVisual Tile Links & Focus */
.hv-tile-link {
  outline: none;
  cursor: pointer;
  display: block;
}

.hv-tile-link:focus-visible {
  outline: 2px solid var(--brand-600);
  outline-offset: 4px;
}

/* 4. HeroVisual SVG Animations */
@keyframes hvPhoneLoad {
  0% {
    opacity: 0;
    transform: translateY(12px);
  }
  100% {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes hvPhoneIdle {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-4px);
  }
}

.hv-phone-group {
  transform-origin: 260px 260px;
  animation: hvPhoneLoad 0.6s ease-out forwards, hvPhoneIdle 4.5s ease-in-out infinite 0.6s;
  transition: transform 0.15s ease-out;
}

.hv-tiles-group {
  transform-origin: 260px 260px;
  transition: transform 0.15s ease-out;
}

.hv-orbit-group {
  transform-origin: 260px 260px;
  transition: transform 0.15s ease-out;
}

/* Orbit circle draw on load */
@keyframes hvOrbitDraw {
  0% {
    stroke-dashoffset: 1300;
    opacity: 0;
  }
  40% {
    opacity: 0.6;
  }
  100% {
    stroke-dashoffset: 0;
    opacity: 0.6;
  }
}

.hv-orbit-path {
  stroke-dasharray: 4 6;
  animation: hvOrbitDraw 1.2s ease-out forwards;
}

/* Tile pop-in animations */
@keyframes hvTilePop {
  0% {
    opacity: 0;
    transform: scale(0.85);
  }
  70% {
    transform: scale(1.05);
  }
  100% {
    opacity: 1;
    transform: scale(1);
  }
}

/* Idle floating animations for tiles */
@keyframes hvFloatTL {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-6px); }
}
@keyframes hvFloatTR {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(6px); }
}
@keyframes hvFloatBL {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-5px); }
}
@keyframes hvFloatBR {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(5px); }
}

.hv-tile-travel {
  animation: hvFloatTL 3.6s ease-in-out infinite;
}
.hv-tile-gift {
  animation: hvFloatTR 4.2s ease-in-out infinite;
}
.hv-tile-recharge {
  animation: hvFloatBL 4.8s ease-in-out infinite;
}
.hv-tile-bills {
  animation: hvFloatBR 3.8s ease-in-out infinite;
}

/* Micro-animations */
@keyframes hvCoinFlip {
  0%, 82%, 100% { transform: rotateY(0deg); }
  90% { transform: rotateY(360deg); }
}
.hv-coin-anim {
  transform-origin: 0px 0px;
  animation: hvCoinFlip 6s ease-in-out infinite;
}

@keyframes hvSignalPulse {
  0%, 100% { opacity: 0.35; }
  50% { opacity: 1; }
}
.hv-signal-arc {
  animation: hvSignalPulse 2.4s ease-in-out infinite;
}

@keyframes hvSparkleTwinkle {
  0%, 100% { opacity: 0.35; transform: scale(0.75); }
  50% { opacity: 1; transform: scale(1.15) rotate(15deg); }
}
.hv-sparkle {
  transform-origin: center;
  animation: hvSparkleTwinkle 2.2s ease-in-out infinite;
}

/* Traveling Dots Along Connectors Toward Phone */
@keyframes hvDotTravelTL {
  0% { transform: translate(115px, 115px); opacity: 0; }
  15% { opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translate(195px, 175px); opacity: 0; }
}
@keyframes hvDotTravelTR {
  0% { transform: translate(405px, 115px); opacity: 0; }
  15% { opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translate(325px, 175px); opacity: 0; }
}
@keyframes hvDotTravelBL {
  0% { transform: translate(115px, 405px); opacity: 0; }
  15% { opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translate(195px, 345px); opacity: 0; }
}
@keyframes hvDotTravelBR {
  0% { transform: translate(405px, 405px); opacity: 0; }
  15% { opacity: 1; }
  85% { opacity: 1; }
  100% { transform: translate(325px, 345px); opacity: 0; }
}

.hv-dot-tl { animation: hvDotTravelTL 3.5s cubic-bezier(0.4, 0, 0.2, 1) infinite; }
.hv-dot-tr { animation: hvDotTravelTR 4.2s cubic-bezier(0.4, 0, 0.2, 1) infinite 0.7s; }
.hv-dot-bl { animation: hvDotTravelBL 3.8s cubic-bezier(0.4, 0, 0.2, 1) infinite 1.4s; }
.hv-dot-br { animation: hvDotTravelBR 4.5s cubic-bezier(0.4, 0, 0.2, 1) infinite 2.1s; }

/* Paper Plane Flight Arc */
@keyframes hvPlaneFly {
  0% {
    transform: translate(115px, 115px) rotate(-15deg);
    opacity: 0;
  }
  15% {
    opacity: 1;
  }
  50% {
    transform: translate(260px, 45px) rotate(5deg);
  }
  85% {
    opacity: 1;
  }
  100% {
    transform: translate(405px, 115px) rotate(25deg);
    opacity: 0;
  }
}
.hv-orbit-plane {
  animation: hvPlaneFly 6.5s cubic-bezier(0.4, 0, 0.2, 1) infinite;
}

/* Screen Slides: Cross-fade + Upward slide 300ms */
.hv-screen-slide {
  opacity: 0;
  pointer-events: none;
  transform: translateY(8px);
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.hv-screen-slide.is-active {
  opacity: 1;
  pointer-events: auto;
  transform: translateY(0);
}

/* Progress bar fill over 2s */
@keyframes hvProgressFill {
  0% { width: 0px; }
  100% { width: 90px; }
}

.hv-screen-slide.is-active .hv-progress-fill {
  animation: hvProgressFill 2s linear forwards;
}

/* Check badge pops in at 2s */
@keyframes hvCheckPop {
  0% {
    opacity: 0;
    transform: scale(0.3);
  }
  70% {
    transform: scale(1.2);
  }
  100% {
    opacity: 1;
    transform: scale(1);
  }
}

.hv-check-badge {
  opacity: 0;
  transform-origin: 0px 0px;
}

.hv-screen-slide.is-active .hv-check-badge {
  animation: hvCheckPop 0.35s ease-out forwards 2s;
}

/* Hovered state: hold progress at 100% & badge visible */
.hv-hovered .hv-screen-slide.is-active .hv-progress-fill {
  width: 90px !important;
  animation: none !important;
}
.hv-hovered .hv-screen-slide.is-active .hv-check-badge {
  opacity: 1 !important;
  transform: scale(1) !important;
  animation: none !important;
}

/* Paused when off-screen or tab hidden */
.hv-paused * {
  animation-play-state: paused !important;
}

/* Reduced Motion: Static composition */
@media (prefers-reduced-motion: reduce) {
  .hero-visual-wrap * {
    animation: none !important;
    transition: none !important;
  }
  .hv-orbit-plane,
  .hv-travel-dot {
    display: none !important;
  }
  .hv-screen-slide {
    display: none !important;
    opacity: 0 !important;
  }
  .hv-screen-slide[data-service="recharge"] {
    display: block !important;
    opacity: 1 !important;
    transform: none !important;
  }
  .hv-screen-slide[data-service="recharge"] .hv-progress-fill {
    width: 90px !important;
  }
  .hv-screen-slide[data-service="recharge"] .hv-check-badge {
    opacity: 1 !important;
    transform: scale(1) !important;
  }
}

/* 5. Bottom Contact Section */
.home-contact-section {
  background: var(--brand-50, #F7F4FD);
  padding: 72px 0;
  position: relative;
  border-top: 1px solid var(--border);
}

@media (max-width: 768px) {
  .home-contact-section {
    padding: 48px 0;
  }
}

.home-contact-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 48px;
  align-items: start;
}

@media (min-width: 992px) {
  .home-contact-grid {
    grid-template-columns: 1fr 480px;
    gap: 48px;
  }
}

.home-contact-info-col {
  display: flex;
  flex-direction: column;
}

.contact-eyebrow {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  font-weight: 700;
  color: var(--brand-600);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 12px;
}

.contact-eyebrow-line {
  display: inline-block;
  width: 20px;
  height: 1.5px;
  background: var(--brand-600);
}

.home-contact-title {
  font-size: 28px;
  font-weight: 800;
  color: var(--text-strong);
  line-height: 1.25;
  margin-bottom: 12px;
  max-width: 480px;
}

.home-contact-subtitle {
  font-size: 15px;
  color: var(--text-body);
  line-height: 1.5;
  margin-bottom: 32px;
  max-width: 440px;
}

.contact-details-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.contact-detail-item {
  display: flex;
  align-items: flex-start;
  gap: 14px;
}

.contact-detail-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background: #FFFFFF;
  border: 1px solid var(--border);
  color: var(--brand-600);
  flex-shrink: 0;
}

.contact-detail-text {
  display: flex;
  flex-direction: column;
}

.contact-detail-label {
  font-size: 11px;
  font-weight: 700;
  color: var(--text-muted);
  letter-spacing: 0.05em;
  margin-bottom: 2px;
}

.contact-detail-link,
.contact-detail-val {
  font-size: 14px;
  font-weight: 600;
  color: var(--text-strong);
  text-decoration: none;
  font-style: normal;
}

.contact-detail-link:hover {
  color: var(--brand-600);
  text-decoration: underline;
}

.home-contact-form-col {
  width: 100%;
}

.home-contact-form-col .hero-contact-card {
  max-width: 480px;
  margin: 0 auto;
  background: #FFFFFF;
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 24px;
  box-shadow: 0 4px 20px rgba(43, 27, 84, 0.06);
}

/* Glow pulse animation when scrolled to */
@keyframes formGlowPulse {
  0% {
    box-shadow: 0 0 0 0 rgba(109, 79, 201, 0.4);
    border-color: var(--brand-600);
  }
  50% {
    box-shadow: 0 0 0 10px rgba(109, 79, 201, 0);
    border-color: var(--brand-600);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(109, 79, 201, 0);
    border-color: var(--border);
  }
}

.glow-pulse,
.form-glow-pulse {
  animation: formGlowPulse 1.2s ease-out 2 !important;
  border-color: var(--brand-600) !important;
}
'''

with open('css/style.css', 'a', encoding='utf-8') as f:
    f.write(css_rules)

print("Appended CSS rules successfully!")

