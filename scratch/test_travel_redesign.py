import os
import time
from playwright.sync_api import sync_playwright

OUT_DIR = os.path.join(os.path.dirname(__file__), "screenshots", "travel_after")
os.makedirs(OUT_DIR, exist_ok=True)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        # 1. Test 1280px Desktop
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        console_errors = []
        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: console_errors.append(str(err)))

        print("Navigating to http://localhost:8080/#/travel...")
        page.goto("http://localhost:8080/#/travel", wait_until="networkidle")
        time.sleep(2)

        # Check console errors
        print(f"Console errors: {len(console_errors)}")
        for err in console_errors:
            print("  [ERROR]", err)

        # 1280px Desktop initial viewport
        page.screenshot(path=os.path.join(OUT_DIR, "travel_listing_1280px_viewport.png"))
        page.screenshot(path=os.path.join(OUT_DIR, "travel_listing_1280px_full.png"), full_page=True)

        # Scroll down to verify sticky sidebar behaviour (no tall header bar blocking cards)
        page.evaluate("window.scrollBy(0, 600)")
        time.sleep(1)
        page.screenshot(path=os.path.join(OUT_DIR, "travel_scrolled_1280px.png"))
        page.evaluate("window.scrollTo(0, 0)")
        time.sleep(1)

        # 2. Test Card Close-up
        card = page.locator(".travel-card").first
        if card.count() > 0:
            card.scroll_into_view_if_needed()
            time.sleep(0.5)
            card.screenshot(path=os.path.join(OUT_DIR, "travel_card_closeup.png"))

        # 3. Test Enquiry Modal on Desktop (1280px)
        enquire_btn = page.locator(".travel-card .btn-primary:has-text('Enquire')").first
        if enquire_btn.count() > 0:
            enquire_btn.click()
            time.sleep(1)
            page.screenshot(path=os.path.join(OUT_DIR, "enquiry_modal_1280px.png"))
            # Close modal via close button
            close_btn = page.locator(".modal-close-icon-btn")
            if close_btn.count() > 0:
                close_btn.click()
                time.sleep(0.5)

        # 4. Test 1536px Extra Wide Desktop
        page_1536 = browser.new_page(viewport={"width": 1536, "height": 864})
        page_1536.goto("http://localhost:8080/#/travel", wait_until="networkidle")
        time.sleep(1.5)
        page_1536.screenshot(path=os.path.join(OUT_DIR, "travel_listing_1536px_viewport.png"))
        page_1536.screenshot(path=os.path.join(OUT_DIR, "travel_listing_1536px_full.png"), full_page=True)
        page_1536.evaluate("window.scrollBy(0, 600)")
        time.sleep(1)
        page_1536.screenshot(path=os.path.join(OUT_DIR, "travel_scrolled_1536px.png"))
        page_1536.close()

        # 5. Test 768px Tablet
        page_768 = browser.new_page(viewport={"width": 768, "height": 1024})
        page_768.goto("http://localhost:8080/#/travel", wait_until="networkidle")
        time.sleep(1.5)
        page_768.screenshot(path=os.path.join(OUT_DIR, "travel_listing_768px_viewport.png"))
        page_768.screenshot(path=os.path.join(OUT_DIR, "travel_listing_768px_full.png"), full_page=True)
        page_768.evaluate("window.scrollBy(0, 500)")
        time.sleep(1)
        page_768.screenshot(path=os.path.join(OUT_DIR, "travel_scrolled_768px.png"))
        page_768.close()

        # 6. Test 360px Mobile
        page_360 = browser.new_page(viewport={"width": 360, "height": 740})
        page_360.goto("http://localhost:8080/#/travel", wait_until="networkidle")
        time.sleep(1.5)
        page_360.screenshot(path=os.path.join(OUT_DIR, "travel_listing_360px_viewport.png"))
        page_360.screenshot(path=os.path.join(OUT_DIR, "travel_listing_360px_full.png"), full_page=True)
        page_360.evaluate("window.scrollBy(0, 400)")
        time.sleep(1)
        page_360.screenshot(path=os.path.join(OUT_DIR, "travel_scrolled_360px.png"))

        # Mobile Modal
        page_360.evaluate("window.scrollTo(0, 0)")
        time.sleep(0.5)
        enquire_btn_mobile = page_360.locator(".travel-card .btn-primary:has-text('Enquire')").first
        if enquire_btn_mobile.count() > 0:
            enquire_btn_mobile.scroll_into_view_if_needed()
            time.sleep(0.5)
            enquire_btn_mobile.click()
            time.sleep(1)
            page_360.screenshot(path=os.path.join(OUT_DIR, "enquiry_modal_360px.png"))
            # Close modal
            close_btn_mobile = page_360.locator(".modal-close-icon-btn")
            if close_btn_mobile.count() > 0:
                close_btn_mobile.click()
                time.sleep(0.5)

        # 7. Test Mobile Bottom Sheet Filters
        filter_btn_mobile = page_360.locator(".mobile-filter-trigger-btn")
        if filter_btn_mobile.count() > 0:
            filter_btn_mobile.click()
            time.sleep(1)
            page_360.screenshot(path=os.path.join(OUT_DIR, "mobile_filters_sheet_360px.png"))
            page_360.locator(".mobile-sheet-close-btn").click()
            time.sleep(0.5)

        page_360.close()

        # 8. Test 1-2 Matches State & 0 Matches Empty State on Desktop
        # Go to a query that yields 1 package
        page.goto("http://localhost:8080/#/travel?dest=Kashmir", wait_until="networkidle")
        time.sleep(1.5)
        page.screenshot(path=os.path.join(OUT_DIR, "travel_1_match_fill_card.png"))

        # Go to a query that yields 0 packages
        page.goto("http://localhost:8080/#/travel?q=NonExistentDestinationXYZ", wait_until="networkidle")
        time.sleep(1.5)
        page.screenshot(path=os.path.join(OUT_DIR, "travel_0_match_empty_state.png"))

        browser.close()
        print("All test screenshots successfully captured in:", OUT_DIR)

if __name__ == "__main__":
    run()

