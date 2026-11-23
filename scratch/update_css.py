new_css = """

/* ==========================================================================
   HERO VIDEO BACKGROUND & REFINED TRAVEL & GIFT CARD PRESENTATION
   ========================================================================== */

/* 1. Hero video background */
.hero-section {
  position: relative !important;
  overflow: hidden !important;
}

.hero-video-bg-wrap {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 0;
  overflow: hidden;
  pointer-events: none;
}

.hero-bg-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
}

.hero-video-overlay {
  position: absolute;
  inset: 0;
  background: rgba(246, 244, 252, 0.88);
  backdrop-filter: blur(2px);
  z-index: 1;
}

.hero-section .container.relative-z {
  position: relative;
  z-index: 2;
}

/* 2. Travel Cards: Taller 3:4 aspect ratio, top of image complete, no duration badge */
.travel-card-image-led {
  display: block !important;
  width: 100% !important;
  aspect-ratio: 3 / 4 !important; /* Increased card height per user request */
  border-radius: 14px !important;
  overflow: hidden !important;
  position: relative !important;
  border: none !important;
  padding: 0 !important;
  margin: 0 !important;
  background: #EDEBF2 !important;
  cursor: pointer !important;
  text-align: left !important;
  outline: none !important;
  box-shadow: 0 1px 3px rgba(20, 12, 40, 0.06) !important;
  transition: transform 120ms ease, box-shadow 250ms ease !important;
}

.travel-card-img {
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  object-position: top center !important; /* Take complete image from top, crop bottom */
  display: block !important;
  transform: scale(1) !important;
  transition: transform 320ms cubic-bezier(0.2, 0.8, 0.2, 1) !important;
}

.travel-card-duration {
  display: none !important; /* Duration badges removed per user request */
}

/* 3. Gift Card Detail: Voucher Card Image (like image 3, no watermark) */
.detail-voucher-image-box {
  width: 100%;
  max-width: 520px;
  border-radius: 18px;
  overflow: hidden;
  box-shadow: 0 10px 28px rgba(20, 10, 40, 0.12);
  background: transparent;
}

.detail-voucher-img {
  width: 100%;
  height: auto;
  aspect-ratio: 715 / 418;
  object-fit: cover;
  display: block;
  border-radius: 18px;
}

/* 4. Center alignment for gift cards section */
.gift-teaser-section .section-header {
  text-align: center !important;
  max-width: 680px;
  margin: 0 auto 32px !important;
}

.gift-teaser-section .section-eyebrow {
  justify-content: center !important;
}

.giftcards-square-grid {
  justify-content: center !important;
  margin-left: auto !important;
  margin-right: auto !important;
}
"""

with open('css/style.css', 'a', encoding='utf-8') as f:
    f.write(new_css)

print('Appended refined CSS to css/style.css')

