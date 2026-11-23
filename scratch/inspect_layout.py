import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://localhost:8080/#/", wait_until="domcontentloaded")
        await page.wait_for_timeout(1000)
        
        info = await page.evaluate('''() => {
            const grid = document.querySelector('.hero-grid');
            const left = document.querySelector('.hero-content');
            const right = document.querySelector('.hero-visual-col');
            const svg = document.querySelector('.hero-visual-svg');
            
            return {
                gridRect: grid ? grid.getBoundingClientRect() : null,
                leftRect: left ? left.getBoundingClientRect() : null,
                rightRect: right ? right.getBoundingClientRect() : null,
                svgRect: svg ? svg.getBoundingClientRect() : null,
                gridComputed: grid ? window.getComputedStyle(grid).gridTemplateColumns : null,
                rightComputed: right ? window.getComputedStyle(right).display : null,
            };
        }''')
        print("Inspection Info:", info)
        await browser.close()

if __name__ == '__main__':
    asyncio.run(inspect())

