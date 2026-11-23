import asyncio
from playwright.async_api import async_playwright
import os

BASE_URL = 'http://localhost:8080'
OUTPUT_DIR = r'C:/Users/vaish/.gemini/antigravity/brain/2f4d5360-9d85-4643-a6e1-3d92bcabbb8d/screenshots/redesign_before'
os.makedirs(OUTPUT_DIR, exist_ok=True)

VIEWPORTS = [
    (360, 740, '360px'),
    (768, 1024, '768px'),
    (1280, 800, '1280px'),
    (1536, 960, '1536px')
]

PAGES = [
    ('travel', f'{BASE_URL}/#/travel'),
    ('giftcards', f'{BASE_URL}/#/gift-cards'),
    ('flipkart_detail', f'{BASE_URL}/#/gift-cards/flipkart')
]

async def capture():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        for page_name, url in PAGES:
            for w, h, vp_label in VIEWPORTS:
                ctx = await browser.new_context(viewport={'width': w, 'height': h})
                page = await ctx.new_page()
                try:
                    await page.goto(url, wait_until='networkidle', timeout=15000)
                    await page.wait_for_timeout(600)
                    out_path = os.path.join(OUTPUT_DIR, f'{page_name}_{vp_label}.png')
                    await page.screenshot(path=out_path, full_page=False)
                    print(f'Captured {out_path}')
                except Exception as e:
                    print(f'Error capturing {page_name} {vp_label}: {e}')
                finally:
                    await ctx.close()
        await browser.close()

if __name__ == '__main__':
    asyncio.run(capture())

