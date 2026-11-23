from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.set_viewport_size({'width': 1280, 'height': 900})
    page.goto('http://localhost:8080/#/', wait_until='networkidle')
    page.wait_for_timeout(800)

    # Services screenshot
    services_el = page.query_selector('#services')
    if services_el:
        services_el.scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        page.screenshot(path='scratch/screenshots/after/services_uniform_1280px.png')
        print('Captured services_uniform_1280px.png')

    # Why partner screenshot
    why_el = page.query_selector('#why-partner')
    if why_el:
        why_el.scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        page.screenshot(path='scratch/screenshots/after/why_uniform_1280px.png')
        print('Captured why_uniform_1280px.png')

    # Check cards count and bounding boxes in services
    cards = page.query_selector_all('.service-grid-card')
    print('Services cards count:', len(cards))
    for i, c in enumerate(cards):
        bb = c.bounding_box()
        print(f'Card {i+1}: width={bb["width"]:.1f}, height={bb["height"]:.1f}')

    # Check why cards count and bounding boxes
    why_cards = page.query_selector_all('.why-card')
    print('Why cards count:', len(why_cards))
    for i, c in enumerate(why_cards):
        bb = c.bounding_box()
        print(f'Why Card {i+1}: width={bb["width"]:.1f}, height={bb["height"]:.1f}')

    browser.close()

