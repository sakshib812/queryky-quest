import os
import re
import json
from playwright.sync_api import sync_playwright

BASE_URL = 'http://localhost:8080'
AFTER_DIR = 'scratch/screenshots/after'
os.makedirs(AFTER_DIR, exist_ok=True)

WIDTHS = [360, 768, 1280, 1536]
HEIGHT = 900

def run_checks():
    report = {
        'nav_contact_removed': False,
        'mobile_nav_contact_removed': False,
        'faq_items_count': 0,
        'faq_toggle_success': False,
        'horizontal_overflows': {},
        'travel_banner_padding': 0,
        'travel_filters_2rows': False,
        'travel_cards_count': 0,
        'headings_centered': {},
        'screenshots_taken': 0
    }

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        page = context.new_page()

        # 1. Check Navbar & Contact removal at 1280px
        page.set_viewport_size({'width': 1280, 'height': HEIGHT})
        page.goto(BASE_URL, wait_until='networkidle')
        page.wait_for_timeout(1000)

        nav_links = page.eval_on_selector_all('.nav-menu a', 'els => els.map(e => e.textContent.trim())')
        print('Navbar links:', nav_links)
        report['nav_contact_removed'] = ('Contact' not in nav_links)

        # 2. Check FAQ section
        faq_items = page.query_selector_all('.faq-accordion-item')
        report['faq_items_count'] = len(faq_items)
        print('FAQ items count:', len(faq_items))

        # Check first item is open & toggle
        if len(faq_items) > 0:
            first_ans = page.eval_on_selector('.faq-accordion-item .faq-answer-body', 'el => el ? el.textContent.trim() : ""')
            print('First FAQ answer snippet:', first_ans[:60])
            page.click('.faq-accordion-item:nth-child(2) .faq-question-btn')
            page.wait_for_timeout(400)
            second_open = page.eval_on_selector('.faq-accordion-item:nth-child(2)', 'el => el.classList.contains("is-open")')
            report['faq_toggle_success'] = second_open
            print('FAQ toggle second item open:', second_open)

        # 3. Check Section Headings Alignment (Are they centered?)
        headings = [
            ('services', '#services .section-title'),
            ('bill_payments', '#bill-payments .section-title'),
            ('travel_teaser', '#travel-teaser .section-title'),
            ('gift_cards', '#gift-cards-teaser .section-title'),
            ('why_partner', '#why-partner .section-title'),
            ('roles', '#roles .section-title'),
            ('how_we_work', '#how-we-work .section-title'),
            ('documents', '#documents .section-title'),
            ('faq', '#faq .section-title')
        ]

        for name, sel in headings:
            align = page.eval_on_selector(sel, 'el => window.getComputedStyle(el).textAlign')
            report['headings_centered'][name] = (align == 'center')
            print(f'Heading {name} align:', align)

        # 4. Check Mobile menu does not have Contact
        page.set_viewport_size({'width': 360, 'height': HEIGHT})
        page.goto(BASE_URL, wait_until='networkidle')
        page.wait_for_timeout(500)
        page.click('.mobile-menu-toggle-btn')
        page.wait_for_timeout(400)
        mob_links = page.eval_on_selector_all('.mobile-nav-drawer a', 'els => els.map(e => e.textContent.trim())')
        print('Mobile nav links:', mob_links)
        report['mobile_nav_contact_removed'] = ('Contact' not in mob_links)

        # 5. Check Travel Page
        page.set_viewport_size({'width': 1280, 'height': HEIGHT})
        page.goto(BASE_URL + '/#/travel', wait_until='networkidle')
        page.wait_for_timeout(1000)

        banner_pt = page.eval_on_selector('.page-banner', 'el => parseInt(window.getComputedStyle(el).paddingTop)')
        report['travel_banner_padding'] = banner_pt
        print('Travel banner padding top:', banner_pt)

        has_r1 = page.query_selector('.travel-filter-row-1') is not None
        has_r2 = page.query_selector('.travel-filter-row-2') is not None
        report['travel_filters_2rows'] = (has_r1 and has_r2)
        print('Travel filters 2 rows:', has_r1 and has_r2)

        cards_count = len(page.query_selector_all('.travel-card'))
        report['travel_cards_count'] = cards_count
        print('Travel cards count:', cards_count)

        # 6. Check horizontal overflow at all widths for all routes
        routes = ['/', '/#/travel', '/#/gift-cards', '/#/contact', '/#/privacy-policy']
        for w in WIDTHS:
            page.set_viewport_size({'width': w, 'height': HEIGHT})
            for r in routes:
                page.goto(BASE_URL + r, wait_until='networkidle')
                page.wait_for_timeout(400)
                overflow = page.evaluate('() => document.documentElement.scrollWidth > document.documentElement.clientWidth')
                key = f'{r}@{w}'
                report['horizontal_overflows'][key] = overflow
                if overflow:
                    sw = page.evaluate('() => document.documentElement.scrollWidth')
                    cw = page.evaluate('() => document.documentElement.clientWidth')
                    print(f'OVERFLOW on {key}: scrollWidth={sw}, clientWidth={cw}')

        # 7. Capture AFTER Screenshots at all widths
        sections_home = [
            ('hero', '#hero'),
            ('services', '#services'),
            ('bill_payments', '#bill-payments'),
            ('travel_teaser', '#travel-teaser'),
            ('gift_cards_teaser', '#gift-cards-teaser'),
            ('why_partner', '#why-partner'),
            ('roles', '#roles'),
            ('how_we_work', '#how-we-work'),
            ('documents', '#documents'),
            ('stats', '#stats'),
            ('faq', '#faq'),
            ('footer', 'footer.site-footer-navy')
        ]

        pages_other = [
            ('travel_page', '/#/travel'),
            ('travel_detail', '/#/travel/kashmir-paradise-on-earth'),
            ('gift_cards_page', '/#/gift-cards'),
            ('contact_page', '/#/contact'),
            ('privacy_policy', '/#/privacy-policy')
        ]

        print('Capturing after screenshots...')
        count = 0
        for w in WIDTHS:
            page.set_viewport_size({'width': w, 'height': HEIGHT})

            page.goto(BASE_URL + '/#/', wait_until='networkidle')
            page.wait_for_timeout(800)

            page.screenshot(path=f'{AFTER_DIR}/home_full_{w}px.png', full_page=True)
            count += 1

            for s_name, s_sel in sections_home:
                el = page.query_selector(s_sel)
                if el:
                    el.scroll_into_view_if_needed()
                    page.wait_for_timeout(200)
                    page.screenshot(path=f'{AFTER_DIR}/home_{s_name}_{w}px.png')
                    count += 1

            for p_name, p_route in pages_other:
                page.goto(BASE_URL + p_route, wait_until='networkidle')
                page.wait_for_timeout(800)
                page.screenshot(path=f'{AFTER_DIR}/{p_name}_{w}px.png')
                count += 1

        report['screenshots_taken'] = count
        print(f'Total after screenshots taken: {count}')
        browser.close()

    print('\n=== QA VERIFICATION RESULTS ===')
    print(json.dumps(report, indent=2))
    with open('scratch/qa_results.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

if __name__ == '__main__':
    run_checks()
