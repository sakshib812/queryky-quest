import asyncio
from playwright.async_api import async_playwright
import os

out_dir = r'C:\Users\vaish\.gemini\antigravity\brain\2f4d5360-9d85-4643-a6e1-3d92bcabbb8d\screenshots\hero_visual_before'
os.makedirs(out_dir, exist_ok=True)

viewports = [
    ('360px', 360, 800),
    ('768px', 768, 1024),
    ('1280px', 1280, 800),
    ('1536px', 1536, 900)
]

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for label, w, h in viewports:
            context = await browser.new_context(viewport={'width': w, 'height': h})
            page = await context.new_page()
            await page.goto('http://localhost:8080/#/', wait_until='domcontentloaded')
            await page.wait_for_timeout(1500)
            hero = await page.query_selector('#hero')
            if hero:
                await hero.screenshot(path=os.path.join(out_dir, f'hero_before_{label}.png'))
            else:
                await page.screenshot(path=os.path.join(out_dir, f'hero_before_{label}.png'))
            print(f'Captured before screenshot at {label}')
            await context.close()
        await browser.close()
        print('All before screenshots captured successfully.')

asyncio.run(main())

