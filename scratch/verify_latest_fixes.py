import asyncio
import os
from playwright.async_api import async_playwright

output_dir = r"C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\latest_user_fixes"
os.makedirs(output_dir, exist_ok=True)

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        
        await page.goto("http://localhost:8080/#/", wait_until="domcontentloaded")
        await page.wait_for_timeout(1500)
        
        # Check computed styles
        info = await page.evaluate('''() => {
            const video = document.querySelector('.hero-bg-video');
            const header = document.querySelector('.site-header');
            const gcGrid = document.querySelector('.giftcards-square-grid');
            const logo = document.querySelector('.brand-logo-img');
            
            return {
                videoDisplay: video ? window.getComputedStyle(video).display : null,
                videoOpacity: video ? window.getComputedStyle(video).opacity : null,
                videoRect: video ? video.getBoundingClientRect() : null,
                headerHeight: header ? window.getComputedStyle(header).height : null,
                headerPadding: header ? window.getComputedStyle(header).padding : null,
                gcGridRect: gcGrid ? gcGrid.getBoundingClientRect() : null,
                gcGridDisplay: gcGrid ? window.getComputedStyle(gcGrid).display : null,
                gcGridJustify: gcGrid ? window.getComputedStyle(gcGrid).justifyContent : null,
                logoSrc: logo ? logo.getAttribute('src') : null,
            };
        }''')
        print("Verification Info:", info)
        
        # Screenshot hero
        hero = await page.query_selector("#hero")
        if hero:
            await hero.screenshot(path=os.path.join(output_dir, "hero_with_video_and_new_logo.png"))
            print("Captured hero_with_video_and_new_logo.png")
            
        # Screenshot gift cards
        gc = await page.query_selector("#gift-cards")
        if gc:
            await gc.screenshot(path=os.path.join(output_dir, "gift_cards_centered.png"))
            print("Captured gift_cards_centered.png")
            
        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())

