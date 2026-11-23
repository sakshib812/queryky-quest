import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1280, 'height': 1200})
        abs_path = os.path.abspath('scratch/view_assets.html')
        await page.goto('file:///' + abs_path.replace('\\', '/'))
        await page.wait_for_timeout(1000)
        await page.screenshot(path='scratch/assets_overview.png', full_page=True)
        await browser.close()
        print('Saved scratch/assets_overview.png')

asyncio.run(main())

