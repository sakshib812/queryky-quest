import asyncio
from playwright.async_api import async_playwright
import os

out_dir = r'C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\latest_verification'
os.makedirs(out_dir, exist_ok=True)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        # 1. Home Page - Hero with background video
        print('Testing Home Page Hero with Video...')
        await page.goto('http://localhost:8080/#/', wait_until='domcontentloaded')
        await page.wait_for_timeout(1500)
        
        # Verify video element
        video = await page.query_selector('.hero-bg-video')
        print('Video element present:', video is not None)
        await page.screenshot(path=os.path.join(out_dir, 'home_hero_with_video.png'))

        # 2. Home Page - Travel Teaser
        print('Testing Home Page Travel Teaser...')
        travel_teaser = await page.query_selector('#travel-teaser')
        if travel_teaser:
            await travel_teaser.scroll_into_view_if_needed()
            await page.wait_for_timeout(600)
            await page.screenshot(path=os.path.join(out_dir, 'home_travel_teaser.png'))

        # 3. Home Page - Gift Cards Teaser (Centrally Aligned)
        print('Testing Home Page Gift Cards Teaser...')
        gc_teaser = await page.query_selector('#gift-cards-teaser')
        if gc_teaser:
            await gc_teaser.scroll_into_view_if_needed()
            await page.wait_for_timeout(600)
            await page.screenshot(path=os.path.join(out_dir, 'home_giftcards_teaser.png'))

        # 4. Travel Page - Taller Cards, top uncropped, no duration badges
        print('Testing /travel page...')
        await page.goto('http://localhost:8080/#/travel', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        await page.screenshot(path=os.path.join(out_dir, 'travel_page_tall_cards.png'))

        first_card = await page.query_selector('.travel-card-image-led')
        if first_card:
            box = await first_card.bounding_box()
            print(f'Travel card size: {box["width"]:.1f} x {box["height"]:.1f} (ratio={box["width"]/box["height"]:.2f})')
        duration_el = await page.query_selector('.travel-card-duration')
        print('Duration badge visible:', duration_el is not None and await duration_el.is_visible())

        # 5. Gift Cards Page
        print('Testing /gift-cards page...')
        await page.goto('http://localhost:8080/#/gift-cards', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        await page.screenshot(path=os.path.join(out_dir, 'giftcards_page.png'))

        # 6. Gift Card Detail - Amazon (/gift-cards/amazon)
        print('Testing /gift-cards/amazon with clean voucher card...')
        await page.goto('http://localhost:8080/#/gift-cards/amazon', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        await page.screenshot(path=os.path.join(out_dir, 'giftcard_amazon_detail_voucher.png'))

        # 7. Gift Card Detail - Zomato (/gift-cards/zomato)
        print('Testing /gift-cards/zomato...')
        await page.goto('http://localhost:8080/#/gift-cards/zomato', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        await page.screenshot(path=os.path.join(out_dir, 'giftcard_zomato_detail_voucher.png'))

        # 8. Gift Card Detail - IKEA (/gift-cards/ikea)
        print('Testing /gift-cards/ikea...')
        await page.goto('http://localhost:8080/#/gift-cards/ikea', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        await page.screenshot(path=os.path.join(out_dir, 'giftcard_ikea_detail_voucher.png'))

        await browser.close()
        print('All screenshots captured successfully!')

asyncio.run(main())
