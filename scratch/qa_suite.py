import asyncio
import os
import json
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8080"
SCREENSHOT_DIR = "C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

viewports = {
    "360px": {"width": 360, "height": 740},
    "768px": {"width": 768, "height": 1024},
    "1280px": {"width": 1280, "height": 800},
    "1536px": {"width": 1536, "height": 900}
}

async def run_qa():
    results = {}
    console_errors = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        
        # Test across all viewports
        for vp_name, vp_size in viewports.items():
            context = await browser.new_context(viewport=vp_size)
            page = await context.new_page()
            
            def handle_console(msg):
                if msg.type == 'error':
                    console_errors.append(f"[{vp_name}] {msg.text}")
            page.on("console", handle_console)

            # 1. Home page
            await page.goto(f"{BASE_URL}/#/", wait_until="networkidle")
            await page.wait_for_timeout(1000)
            await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"home_{vp_name}.png"), full_page=False)

            # 2. Travel page
            await page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
            await page.wait_for_timeout(1000)
            await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"travel_{vp_name}.png"), full_page=False)

            # 3. Gift Cards page
            await page.goto(f"{BASE_URL}/#/gift-cards", wait_until="networkidle")
            await page.wait_for_timeout(1000)
            await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"giftcards_{vp_name}.png"), full_page=False)

            # 4. Gift Card Detail page (Amazon)
            await page.goto(f"{BASE_URL}/#/gift-cards/amazon", wait_until="networkidle")
            await page.wait_for_timeout(1000)
            await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"giftcard_detail_amazon_{vp_name}.png"), full_page=False)

            # 5. Travel Popup Modal
            if vp_name in ["360px", "1280px"]:
                await page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
                await page.wait_for_timeout(500)
                first_enquire = await page.query_selector(".package-card-enquire-btn")
                if first_enquire:
                    await first_enquire.click()
                    await page.wait_for_selector(".shared-modal-dialog", state="visible")
                    await page.wait_for_timeout(500)
                    await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"travel_modal_{vp_name}.png"))

            # 6. Gift Card Popup Modal
            if vp_name in ["360px", "1280px"]:
                await page.goto(f"{BASE_URL}/#/gift-cards/amazon", wait_until="networkidle")
                await page.wait_for_timeout(500)
                get_card_btn = await page.query_selector(".get-card-btn")
                if get_card_btn:
                    await get_card_btn.click()
                    await page.wait_for_selector(".shared-modal-dialog", state="visible")
                    await page.wait_for_timeout(500)
                    await page.screenshot(path=os.path.join(SCREENSHOT_DIR, f"giftcard_modal_{vp_name}.png"))

            await context.close()

        # Detailed Functional QA
        qa_context = await browser.new_context(viewport={"width": 1280, "height": 800})
        qa_page = await qa_context.new_page()

        # Test 1: Redirect /travel/some-old-slug -> /travel
        await qa_page.goto(f"{BASE_URL}/#/travel/kashmir-paradise", wait_until="networkidle")
        await qa_page.wait_for_timeout(500)
        curr_url = qa_page.url
        results["redirect_old_travel_slug"] = curr_url.endswith("/travel")

        # Test 2: Check destination sections on /travel (exactly 5 sections, exactly 10 cards)
        await qa_page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
        dest_sections = await qa_page.query_selector_all(".destination-section")
        results["travel_destinations_count"] = len(dest_sections)
        all_pkg_cards = await qa_page.query_selector_all(".simple-package-card")
        results["travel_cards_count"] = len(all_pkg_cards)

        # Check no price on /travel
        travel_text = await qa_page.inner_text("body")
        has_price_travel = "₹" in travel_text or "starting from" in travel_text.lower()
        results["travel_has_no_prices"] = not has_price_travel

        # Check no filters on /travel
        has_filter_travel = "filter" in travel_text.lower() or "duration" in travel_text.lower() and "budget" in travel_text.lower()
        results["travel_has_no_filters"] = not has_filter_travel

        # Test 3: Travel modal submission
        enquire_btn = await qa_page.query_selector(".package-card-enquire-btn")
        await enquire_btn.click()
        await qa_page.wait_for_selector(".shared-modal-dialog", state="visible")
        
        await qa_page.fill("#m-fname", "Vikram")
        await qa_page.fill("#m-lname", "Mehta")
        await qa_page.fill("#m-mobile", "9823012345")
        await qa_page.fill("#m-email", "vikram.mehta@example.com")
        await qa_page.check("input[ng-model='modalForm.consent']")
        
        submit_btn = await qa_page.query_selector(".modal-callback-btn")
        await submit_btn.click()
        await qa_page.wait_for_selector(".modal-success-box", state="visible", timeout=6000)
        success_title = await qa_page.inner_text(".modal-success-title")
        results["travel_modal_submission"] = "Thank you, Vikram!" in success_title

        close_btn = await qa_page.query_selector(".modal-success-close-btn")
        await close_btn.click()
        await qa_page.wait_for_timeout(300)

        # Test 4: Gift cards page (/gift-cards)
        await qa_page.goto(f"{BASE_URL}/#/gift-cards", wait_until="networkidle")
        cat_sections = await qa_page.query_selector_all(".giftcards-category-section")
        results["giftcards_categories_count"] = len(cat_sections)
        brand_cards = await qa_page.query_selector_all(".brand-giftcard-tile")
        results["giftcards_brands_count"] = len(brand_cards)

        # Check no discount on /gift-cards
        gc_text = await qa_page.inner_text("body")
        has_discount = "% off" in gc_text.lower() or "discount" in gc_text.lower()
        results["giftcards_has_no_discounts"] = not has_discount

        # Test 5: Gift Card Detail page amounts & modal
        await qa_page.goto(f"{BASE_URL}/#/gift-cards/amazon", wait_until="networkidle")
        amt_chips = await qa_page.query_selector_all(".amount-chip-btn")
        results["giftcard_detail_chips_count"] = len(amt_chips)

        # Click ₹2,000 chip
        await amt_chips[1].click()
        await qa_page.wait_for_timeout(200)
        selected_val = await qa_page.inner_text(".selected-value-amount")
        results["giftcard_detail_amount_selection"] = "2,000" in selected_val

        # Click Get this card
        get_btn = await qa_page.query_selector(".get-card-btn")
        await get_btn.click()
        await qa_page.wait_for_selector(".shared-modal-dialog", state="visible")
        summary_badge = await qa_page.inner_text(".modal-summary-badge")
        results["giftcard_modal_value_badge"] = "2,000" in summary_badge

        # Fill & submit gift card modal
        await qa_page.fill("#m-fname", "Priya")
        await qa_page.fill("#m-lname", "Nair")
        await qa_page.fill("#m-mobile", "9812345678")
        await qa_page.fill("#m-email", "priya.nair@example.com")
        await qa_page.check("input[ng-model='modalForm.consent']")
        
        gc_submit = await qa_page.query_selector(".modal-callback-btn")
        await gc_submit.click()
        await qa_page.wait_for_selector(".modal-success-box", state="visible", timeout=6000)
        gc_success = await qa_page.inner_text(".modal-success-title")
        results["giftcard_modal_submission"] = "Thank you, Priya!" in gc_success

        # Test 6: Unknown gift card slug -> not found friendly state
        await qa_page.goto(f"{BASE_URL}/#/gift-cards/unknown-xyz", wait_until="networkidle")
        not_found_header = await qa_page.inner_text("h1")
        results["unknown_giftcard_friendly_not_found"] = "Gift card not found" in not_found_header

        # Test 7: Blinkit placeholder check
        await qa_page.goto(f"{BASE_URL}/#/gift-cards/blinkit", wait_until="networkidle")
        placeholder_el = await qa_page.query_selector(".brand-tile-placeholder")
        results["blinkit_renders_placeholder"] = placeholder_el is not None

        # Test 8: Navbar links
        await qa_page.goto(f"{BASE_URL}/#/", wait_until="networkidle")
        travel_nav = await qa_page.query_selector("nav a[href='#/travel']")
        results["navbar_travel_link_present"] = travel_nav is not None
        gc_nav = await qa_page.query_selector("nav a[href='#/gift-cards']")
        results["navbar_giftcards_link_present"] = gc_nav is not None

        await qa_context.close()
        await browser.close()

    results["console_errors"] = console_errors
    print(json.dumps(results, indent=2))

asyncio.run(run_qa())

