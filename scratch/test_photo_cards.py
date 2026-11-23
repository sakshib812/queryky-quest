import asyncio
import os
import json
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8080"
SHOTS_DIR = r"C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/screenshots/travel_photos"
os.makedirs(SHOTS_DIR, exist_ok=True)

VIEWPORTS = [
    (360, 740, "360px"),
    (768, 1024, "768px"),
    (1280, 800, "1280px"),
    (1536, 960, "1536px")
]

async def run_checks():
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        ctx = await browser.new_context(viewport={"width": 1280, "height": 800})
        page = await ctx.new_page()

        # 1. Check /travel
        await page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
        await page.wait_for_timeout(500)

        cards = await page.query_selector_all(".package-card-compact")
        results["total_cards_count"] = len(cards)

        # Check card dimensions
        first_box = await cards[0].bounding_box()
        results["card_width"] = round(first_box["width"])
        results["card_height"] = round(first_box["height"])
        results["card_is_compact_vertical"] = (220 <= first_box["width"] <= 280) and (340 <= first_box["height"] <= 380)

        # Check images
        photo_imgs = await page.query_selector_all(".pkg-photo-img")
        results["cards_with_photo_count"] = len(photo_imgs)

        # Check Bali Honeymoon
        honeymoon_card = None
        for c in cards:
            title_el = await c.query_selector(".pkg-title")
            t_text = await title_el.inner_text() if title_el else ""
            if "Bali Honeymoon" in t_text:
                honeymoon_card = c
                break

        if honeymoon_card:
            has_photo = await honeymoon_card.query_selector(".pkg-photo-img") is not None
            has_svg = await honeymoon_card.query_selector(".pkg-svg-fallback svg") is not None
            results["bali_honeymoon_has_no_photo"] = not has_photo
            results["bali_honeymoon_has_svg_illustration"] = has_svg

        # Check Enquire Now button: text only, no arrow
        first_btn = await cards[0].query_selector(".pkg-enquire-btn-clean")
        btn_text = await first_btn.inner_text()
        has_arrow = "→" in btn_text or "&rarr;" in btn_text
        results["button_is_text_only"] = btn_text.strip() == "Enquire Now" and not has_arrow

        # Check Enquiry Modal opens with photo thumbnail
        await first_btn.click()
        await page.wait_for_selector(".shared-modal-dialog", state="visible")
        modal_thumb_img = await page.query_selector(".modal-summary-thumb-box img")
        results["modal_shows_photo_thumbnail"] = modal_thumb_img is not None
        
        # Screenshot modal
        await page.screenshot(path=os.path.join(SHOTS_DIR, "travel_modal_photo.png"))
        close_btn = await page.query_selector(".shared-modal-close-btn")
        await close_btn.click()
        await page.wait_for_timeout(300)

        # 2. Check Home page Travel teaser
        await page.goto(f"{BASE_URL}/#/", wait_until="networkidle")
        await page.wait_for_timeout(500)
        teaser_cards = await page.query_selector_all("#featured-holidays .package-card-compact")
        results["home_teaser_cards_count"] = len(teaser_cards)

        # 3. Capture screenshots at all 4 viewports
        for w, h, vp_label in VIEWPORTS:
            c = await browser.new_context(viewport={"width": w, "height": h})
            pg = await c.new_page()
            await pg.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(SHOTS_DIR, f"travel_page_{vp_label}.png"))
            await c.close()

        await ctx.close()
        await browser.close()

    print("--- PHOTO CARDS TEST RESULTS ---")
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    asyncio.run(run_checks())

