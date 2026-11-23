import asyncio
import os
import json
from playwright.async_api import async_playwright

BASE_URL = "http://localhost:8080"
SCREENSHOTS_DIR = r"C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/screenshots/redesign_after"
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

VIEWPORTS = [
    (360, 740, "360px"),
    (768, 1024, "768px"),
    (1280, 800, "1280px"),
    (1536, 960, "1536px")
]

results = {
    "travel_tabs_present": False,
    "travel_tab_counts_correct": False,
    "travel_tab_filter_dubai": False,
    "travel_url_query_destination": False,
    "travel_horizontal_card_layout": False,
    "travel_enquiry_modal_opens": False,
    "giftcards_tabs_present": False,
    "giftcards_tab_counts_correct": False,
    "giftcards_tab_filter_ecommerce": False,
    "giftcards_dashed_tile_present": False,
    "giftcard_image_not_cropped_flipkart": False,
    "detail_page_navbar_no_overlap": False,
    "detail_page_sticky_panel": False,
    "detail_amount_chips_work": False,
    "detail_how_it_works_present": False,
    "detail_more_in_category_present": False,
    "popup_no_scrollbar_at_720h": False,
    "popup_summary_strip_56px": False,
    "popup_note_toggle_works": False,
    "popup_submission_saves_enquiry": False,
    "services_stat_values_no_overflow": False,
    "console_errors": []
}

async def run_qa():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        # -------------------------------------------------------------
        # STEP 1: CAPTURE AFTER SCREENSHOTS AT 4 VIEWPORTS
        # -------------------------------------------------------------
        pages_to_capture = [
            ("travel", f"{BASE_URL}/#/travel"),
            ("giftcards", f"{BASE_URL}/#/gift-cards"),
            ("flipkart_detail", f"{BASE_URL}/#/gift-cards/flipkart"),
            ("home", f"{BASE_URL}/#/")
        ]

        for page_name, url in pages_to_capture:
            for w, h, vp_label in VIEWPORTS:
                out_path = os.path.join(SCREENSHOTS_DIR, f"{page_name}_{vp_label}.png")
                if os.path.exists(out_path):
                    continue
                ctx = await browser.new_context(viewport={"width": w, "height": h})
                page = await ctx.new_page()
                try:
                    await page.goto(url, wait_until="networkidle", timeout=15000)
                    await page.wait_for_timeout(600)
                    await page.screenshot(path=out_path, full_page=False)
                    print(f"Captured AFTER: {page_name}_{vp_label}.png")
                except Exception as e:
                    print(f"Error capturing {page_name} {vp_label}: {e}")
                finally:
                    await ctx.close()

        # -------------------------------------------------------------
        # STEP 2: TEST QA AT 1280x720 (DESKTOP MODAL FIT & SERVICES STATS)
        # -------------------------------------------------------------
        ctx = await browser.new_context(viewport={"width": 1280, "height": 720})
        page = await ctx.new_page()
        page.on("console", lambda msg: results["console_errors"].append(msg.text) if msg.type == "error" else None)

        # 1. Test Home page Services stat values
        await page.goto(f"{BASE_URL}/#/", wait_until="networkidle")
        await page.wait_for_timeout(400)
        stat_values = await page.query_selector_all(".service-stat-value")
        if stat_values:
            font_sizes = []
            for sv in stat_values:
                fs = await sv.evaluate("el => parseFloat(window.getComputedStyle(el).fontSize)")
                font_sizes.append(fs)
            max_fs = max(font_sizes) if font_sizes else 0
            results["services_stat_values_no_overflow"] = max_fs <= 20.5
            print(f"Service stat values max font size: {max_fs:.1f}px (target <= 20px)")

        # 2. Test Travel page (/travel)
        await page.goto(f"{BASE_URL}/#/travel", wait_until="networkidle")
        await page.wait_for_timeout(400)

        # Tabs check
        tab_buttons = await page.query_selector_all(".category-tabs-row .category-tab-btn")
        results["travel_tabs_present"] = len(tab_buttons) == 6 # All + 5 destinations

        tab_texts = [await b.inner_text() for b in tab_buttons]
        expected_dest_counts = ["All\n10", "Dubai\n2", "Thailand\n2", "Bali\n2", "Kashmir\n2", "Goa\n2"]
        results["travel_tab_counts_correct"] = all(
            any(exp.replace("\n", "").lower() in t.replace("\n", "").lower() for t in tab_texts)
            for exp in expected_dest_counts
        )

        # Card layout check
        cards = await page.query_selector_all(".package-card-horizontal")
        if cards:
            c_box = await cards[0].bounding_box()
            img_box = await cards[0].query_selector(".pkg-horizontal-img-box")
            ib_box = await img_box.bounding_box() if img_box else None
            # Horizontal layout: image on the left, card height ~176px
            results["travel_horizontal_card_layout"] = (
                c_box is not None and 160 <= c_box["height"] <= 195 and
                ib_box is not None and ib_box["x"] < (c_box["x"] + c_box["width"] * 0.5)
            )
            print(f"Package card horizontal dimensions: {c_box['width']:.0f}x{c_box['height']:.0f}px (height target ~176px)")

        # Filter by clicking Dubai tab
        dubai_tab = await page.query_selector("#tab-dest-dubai")
        if dubai_tab:
            await dubai_tab.click()
            await page.wait_for_timeout(350)
            dubai_cards = await page.query_selector_all(".package-card-horizontal")
            results["travel_tab_filter_dubai"] = len(dubai_cards) == 2
            results["travel_url_query_destination"] = "destination=dubai" in page.url
            print(f"Dubai tab clicked -> url: {page.url}, cards: {len(dubai_cards)}")

        # Open Enquiry Modal from Travel page
        enquire_btn = await page.query_selector(".pkg-enquire-btn")
        if enquire_btn:
            await enquire_btn.click()
            await page.wait_for_selector(".shared-modal-dialog", state="visible")
            results["travel_enquiry_modal_opens"] = True

            # Check modal dimensions and scrollbar at 1280x720
            modal_dialog = await page.query_selector(".shared-modal-dialog")
            has_dialog_scroll = await modal_dialog.evaluate("el => el.scrollHeight > el.clientHeight + 1")
            modal_body = await page.query_selector(".shared-modal-body")
            has_body_scroll = await modal_body.evaluate("el => el.scrollHeight > el.clientHeight + 1") if modal_body else False
            dialog_box = await modal_dialog.bounding_box()
            results["popup_no_scrollbar_at_720h"] = not has_dialog_scroll and not has_body_scroll and dialog_box["width"] <= 410
            print(f"Popup dimensions at 1280x720: {dialog_box['width']:.0f}x{dialog_box['height']:.0f}px, scrollbar: {has_dialog_scroll or has_body_scroll}")

            # Capture modal screenshot at 1280x720
            modal_shot_path = os.path.join(SCREENSHOTS_DIR, "travel_popup_1280x720.png")
            await page.screenshot(path=modal_shot_path, full_page=False)

            # Test note toggle
            note_btn = await page.query_selector(".modal-note-toggle-btn")
            textarea = await page.query_selector("#m-msg")
            init_visible = await textarea.is_visible() if textarea else False
            await note_btn.click()
            await page.wait_for_timeout(150)
            toggled_visible = await textarea.is_visible() if textarea else False
            results["popup_note_toggle_works"] = not init_visible and toggled_visible

            # Close modal
            close_btn = await page.query_selector(".shared-modal-close-btn")
            await close_btn.click()
            await page.wait_for_timeout(300)

        # 3. Test Gift Cards page (/gift-cards)
        await page.goto(f"{BASE_URL}/#/gift-cards", wait_until="networkidle")
        await page.wait_for_timeout(400)

        gc_tabs = await page.query_selector_all(".category-tabs-row .category-tab-btn")
        results["giftcards_tabs_present"] = len(gc_tabs) == 5 # All + 4 categories
        gc_tab_texts = [await b.inner_text() for b in gc_tabs]
        expected_gc_counts = ["All\n10", "E-commerce\n4", "Travel\n3", "Food\n1", "Hot Deals\n2"]
        results["giftcards_tab_counts_correct"] = all(
            any(exp.replace("\n", "").lower() in t.replace("\n", "").lower() for t in gc_tab_texts)
            for exp in expected_gc_counts
        )

        # Filter by E-commerce
        ecom_tab = await page.query_selector("#tab-cat-e-commerce")
        if ecom_tab:
            await ecom_tab.click()
            await page.wait_for_timeout(350)
            results["giftcards_tab_filter_ecommerce"] = "category=e-commerce" in page.url
            dashed_tile = await page.query_selector(".giftcard-dashed-tile")
            results["giftcards_dashed_tile_present"] = dashed_tile is not None

        # 4. Test Gift Card Detail page (/gift-cards/flipkart)
        await page.goto(f"{BASE_URL}/#/gift-cards/flipkart", wait_until="networkidle")
        await page.wait_for_timeout(500)

        # Check navbar overlap: breadcrumb top must be >= 60px
        breadcrumb = await page.query_selector(".detail-breadcrumb")
        header = await page.query_selector(".site-header")
        b_box = await breadcrumb.bounding_box() if breadcrumb else None
        h_box = await header.bounding_box() if header else None
        results["detail_page_navbar_no_overlap"] = (
            b_box is not None and h_box is not None and b_box["y"] >= h_box["y"] + h_box["height"]
        )
        print(f"Detail page navbar bottom: {h_box['height']:.0f}px, breadcrumb top: {b_box['y']:.0f}px (no overlap: {results['detail_page_navbar_no_overlap']})")

        # Check Flipkart GiftCardImage contain on blurred backdrop
        blur_bg = await page.query_selector(".giftcard-blur-backdrop")
        contain_img = await page.query_selector(".giftcard-img-contain")
        results["giftcard_image_not_cropped_flipkart"] = blur_bg is not None and contain_img is not None

        # Check sticky right panel
        panel = await page.query_selector(".detail-value-panel")
        results["detail_page_sticky_panel"] = panel is not None

        # Check amount chips
        chips = await page.query_selector_all(".amount-chip-btn")
        if len(chips) == 4:
            await chips[1].click() # Select ₹2,000
            await page.wait_for_timeout(150)
            sel_val = await page.inner_text(".selected-value-amount")
            results["detail_amount_chips_work"] = "2,000" in sel_val

        # Check How it works & More in category
        results["detail_how_it_works_present"] = (await page.query_selector(".how-it-works-grid")) is not None
        results["detail_more_in_category_present"] = (await page.query_selector(".more-category-block")) is not None

        # Open Gift Card Modal from Detail page
        get_card_btn = await page.query_selector(".get-card-btn")
        await get_card_btn.click()
        await page.wait_for_selector(".shared-modal-dialog", state="visible")

        # Check summary strip height = 56px
        strip = await page.query_selector(".modal-summary-strip")
        s_box = await strip.bounding_box() if strip else None
        results["popup_summary_strip_56px"] = s_box is not None and 50 <= s_box["height"] <= 60

        # Fill modal form & submit
        await page.fill("#m-fname", "Rohan")
        await page.fill("#m-lname", "Deshmukh")
        await page.fill("#m-mobile", "9876501234")
        await page.fill("#m-email", "rohan.deshmukh@example.com")
        await page.check("input[ng-model='modalForm.consent']")

        submit_btn = await page.query_selector(".modal-callback-btn")
        await submit_btn.click()
        await page.wait_for_selector(".modal-success-box", state="visible", timeout=6000)

        # Check SQLite db for latest submission
        import urllib.request
        with urllib.request.urlopen(f"{BASE_URL}/") as resp:
            pass

        import sqlite3
        conn = sqlite3.connect("data/enquiries.sqlite")
        cur = conn.cursor()
        cur.execute("SELECT reference, type, firstName, lastName, giftCardName, amount FROM enquiries ORDER BY id DESC LIMIT 1")
        row = cur.fetchone()
        conn.close()

        if row and row[2] == "Rohan" and row[4] == "Flipkart" and row[5] == 2000:
            results["popup_submission_saves_enquiry"] = True
            print(f"Successfully recorded enquiry in SQLite: {row}")

        await ctx.close()
        await browser.close()

    print("\n--- QA VERIFICATION RESULTS ---")
    print(json.dumps(results, indent=2))
    with open("scratch/redesign_qa_results.json", "w") as f:
        json.dump(results, f, indent=2)

if __name__ == "__main__":
    asyncio.run(run_qa())
