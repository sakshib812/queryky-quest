import os
from playwright.sync_api import sync_playwright

BASE_URL = 'http://localhost:8080/#/travel'
BEFORE_DIR = 'scratch/screenshots/travel_before'
os.makedirs(BEFORE_DIR, exist_ok=True)

WIDTHS = [360, 768, 1280, 1536]
HEIGHT = 900

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()

    for w in WIDTHS:
        page.set_viewport_size({'width': w, 'height': HEIGHT})
        page.goto(BASE_URL, wait_until='networkidle')
        page.wait_for_timeout(1000)

        # Viewport screenshot
        page.screenshot(path=f'{BEFORE_DIR}/travel_listing_{w}px_viewport.png')
        # Full page screenshot
        page.screenshot(path=f'{BEFORE_DIR}/travel_listing_{w}px_full.png', full_page=True)
        print(f'Captured listing at {w}px')

        # Check filter bar height & sticky behavior when scrolled
        page.evaluate('() => window.scrollTo(0, 400)')
        page.wait_for_timeout(400)
        page.screenshot(path=f'{BEFORE_DIR}/travel_scrolled_{w}px.png')

    # Card close-up at 1280px
    page.set_viewport_size({'width': 1280, 'height': HEIGHT})
    page.goto(BASE_URL, wait_until='networkidle')
    page.wait_for_timeout(800)
    card_el = page.query_selector('.travel-card')
    if card_el:
        card_el.screenshot(path=f'{BEFORE_DIR}/travel_card_closeup.png')
        print('Captured card close-up')

    # Open enquiry modal at 1280px
    enquire_btn = page.query_selector('.travel-card button')
    if enquire_btn:
        enquire_btn.click()
        page.wait_for_timeout(500)
        page.screenshot(path=f'{BEFORE_DIR}/enquiry_modal_1280px.png')
        print('Captured enquiry modal at 1280px')

    # Open enquiry modal at 360px
    page.set_viewport_size({'width': 360, 'height': HEIGHT})
    page.goto(BASE_URL, wait_until='networkidle')
    page.wait_for_timeout(800)
    enquire_btn = page.query_selector('.travel-card button')
    if enquire_btn:
        enquire_btn.click()
        page.wait_for_timeout(500)
        page.screenshot(path=f'{BEFORE_DIR}/enquiry_modal_360px.png')
        print('Captured enquiry modal at 360px')

    browser.close()
print('All before screenshots captured!')

