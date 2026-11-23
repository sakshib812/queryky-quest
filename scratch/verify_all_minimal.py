import asyncio
import os
import json
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8080"
SHOTS_DIR = r"C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\minimal_after"
os.makedirs(SHOTS_DIR, exist_ok=True)

VIEWPORTS = [
    (360, 740, "360px"),
    (768, 1024, "768px"),
    (1280, 800, "1280px"),
    (1536, 960, "1536px")
]

PAGES = [
    ("/#/travel", "travel"),
    ("/#/gift-cards", "giftcards"),
    ("/#/gift-cards/amazon", "giftcard_amazon")
]

async def run_qa():
    report = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # -------------------------------------------------------------
        # 1. TRAVEL PAGE VERIFICATION
        # -------------------------------------------------------------
        ctx = await browser.new_context(viewport={"width": 1280, "height": 800})
        page = await ctx.new_page()
        await page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
        await page.wait_for_timeout(600)

        # Check Travel Tabs
        tabs = await page.query_selector_all(".minimal-tab")
        tab_texts = [await t.inner_text() for t in tabs]
        report["travel_tabs"] = tab_texts
        report["travel_tabs_have_no_counts"] = not any(any(char.isdigit() for char in t) for t in tab_texts)

        # Indicator check
        indicator = await page.query_selector(".minimal-tab-indicator")
        ind_style = await page.evaluate('''() => {
            const ind = document.querySelector(".minimal-tab-indicator");
            return ind ? { left: ind.style.left, width: ind.style.width } : null;
        }''')
        report["travel_tab_indicator_positioned"] = ind_style and bool(ind_style["width"]) and ind_style["width"] != "0px"

        # Check Travel Cards
        cards = await page.query_selector_all(".travel-card-image-led")
        report["travel_cards_count"] = len(cards)

        if cards:
            c_box = await cards[0].bounding_box()
            report["travel_card_aspect_ratio"] = round(c_box["width"] / c_box["height"], 2) # should be ~1.33 (4:3)
            # check that there is NO "Enquire Now" button
            btn_texts = await cards[0].inner_text()
            report["travel_card_has_no_enquire_button"] = "Enquire Now" not in btn_texts

            # Check photos vs placeholder
            imgs = await page.query_selector_all(".travel-card-img")
            report["travel_photo_imgs_count"] = len(imgs)
            placeholders = await page.query_selector_all(".travel-card-placeholder")
            report["travel_placeholders_count"] = len(placeholders)

            # Test FLIP open animation on first card click
            await cards[0].click()
            await page.wait_for_selector(".shared-modal-dialog", state="visible")
            await page.wait_for_timeout(400)

            # Check modal
            modal_thumb = await page.query_selector(".modal-summary-thumb-box img")
            report["travel_modal_has_photo_thumb"] = modal_thumb is not None
            submit_btn = await page.query_selector(".modal-callback-btn")
            s_text = await submit_btn.inner_text() if submit_btn else ""
            report["travel_modal_submit_text"] = s_text.strip()

            await page.screenshot(path=os.path.join(SHOTS_DIR, "travel_modal_1280px.png"))
            # Close modal
            close_btn = await page.query_selector(".shared-modal-close-btn")
            await close_btn.click()
            await page.wait_for_timeout(350)

        # -------------------------------------------------------------
        # 2. GIFT CARDS PAGE VERIFICATION
        # -------------------------------------------------------------
        await page.goto(f"{BASE_URL}/#/gift-cards", wait_until="networkidle")
        await page.wait_for_timeout(600)

        gc_tabs = await page.query_selector_all(".minimal-tab")
        gc_tab_texts = [await t.inner_text() for t in gc_tabs]
        report["giftcard_tabs"] = gc_tab_texts
        report["giftcard_tabs_have_no_counts"] = not any(any(char.isdigit() for char in t) for t in gc_tab_texts)

        # Check Gift Card tiles
        gc_tiles = await page.query_selector_all(".giftcard-square-tile")
        report["giftcard_tiles_count"] = len(gc_tiles)

        if gc_tiles:
            first_frame = await gc_tiles[0].query_selector(".giftcard-square-frame")
            f_box = await first_frame.bounding_box()
            report["giftcard_frame_is_square"] = abs(f_box["width"] - f_box["height"]) < 2

        # Check Blinkit has fallback tile
        blinkit_fb = await page.query_selector(".giftcard-square-fallback")
        report["blinkit_has_fallback_tile"] = blinkit_fb is not None

        # Check Zomato & IKEA images
        zomato_img = await page.query_selector("img[src*='zomato.webp']")
        ikea_img = await page.query_selector("img[src*='ikea.webp']")
        report["zomato_image_found"] = zomato_img is not None
        report["ikea_image_found"] = ikea_img is not None

        # -------------------------------------------------------------
        # 3. GIFT CARD DETAIL PAGE VERIFICATION (/gift-cards/amazon)
        # -------------------------------------------------------------
        await page.goto(f"{BASE_URL}/#/gift-cards/amazon", wait_until="networkidle")
        await page.wait_for_timeout(600)

        detail_img = await page.query_selector(".detail-square-img")
        report["detail_image_present"] = detail_img is not None
        if detail_img:
            d_box = await detail_img.bounding_box()
            report["detail_image_is_square"] = abs(d_box["width"] - d_box["height"]) < 2

        get_card_btn = await page.query_selector(".detail-action-btn")
        report["get_card_btn_present"] = get_card_btn is not None
        if get_card_btn:
            # Click Get this card to test modal
            await get_card_btn.click()
            await page.wait_for_selector(".shared-modal-dialog", state="visible")
            await page.wait_for_timeout(400)
            await page.screenshot(path=os.path.join(SHOTS_DIR, "giftcard_modal_1280px.png"))
            close_btn = await page.query_selector(".shared-modal-close-btn")
            await close_btn.click()
            await page.wait_for_timeout(350)

        # -------------------------------------------------------------
        # 4. CAPTURE AFTER SCREENSHOTS ACROSS 4 BREAKPOINTS
        # -------------------------------------------------------------
        await ctx.close()

        for w, h, vp_label in VIEWPORTS:
            c = await browser.new_context(viewport={"width": w, "height": h})
            p_inst = await c.new_page()
            for route, name in PAGES:
                url = f"{BASE_URL}{route}"
                await p_inst.goto(url, wait_until="networkidle")
                await p_inst.wait_for_timeout(400)
                out_path = os.path.join(SHOTS_DIR, f"{name}_{vp_label}.png")
                await p_inst.screenshot(path=out_path)
            await c.close()

        # Squint test full-page screenshots at 1280px
        c1280 = await browser.new_context(viewport={"width": 1280, "height": 800})
        p_squint = await c1280.new_page()
        for r, name in [("/#/", "home"), ("/#/travel", "travel"), ("/#/gift-cards", "giftcards")]:
            await p_squint.goto(f"{BASE_URL}{r}", wait_until="networkidle")
            await p_squint.wait_for_timeout(500)
            await p_squint.screenshot(path=os.path.join(SHOTS_DIR, f"squint_{name}_full.png"), full_page=True)
        await c1280.close()

        await browser.close()

    print("--- QA VERIFICATION REPORT ---")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    asyncio.run(run_qa())
